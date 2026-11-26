import json
from pathlib import Path

import lmstudio as lms

"""
Do the actual transcription using a VLM with LMStudio python sdk
Run once and check if the image has been done already using file name. If yes skip it

Input: Images
Output: a jsonl file
"""

# ---- Settings ---------------------------------------------------------------
MODEL_NAME = "qwen3-vl-8b-instruct"
IMAGE_DIR = Path("data/scans")
OUTPUT_PATH = Path("data/transcriptions")
OUTPUT_FILE = OUTPUT_PATH / Path("predictions.jsonl")
IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png"}


PROMPT = (
    "Transcris fidèlement ce document manuscrit en français. "
    "Respecte exactement l'orthographe, la ponctuation et les retours à la ligne "
    "de l'original, sans corriger ni reformuler. "
    "Si un mot ou un passage est illisible, écris [illisible] à la place : "
    "ne devine jamais. N'ajoute aucun commentaire, renvoie uniquement la transcription."
)
# -----------------------------------------------------------------------------


def load_done(output_file: Path) -> set[str]:
    """Return the image paths already processed, so a re-run can resume."""
    done = set()
    if output_file.exists():
        with output_file.open(encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line:
                    done.add(json.loads(line)["image"])
    return done


def main():
    image_paths = sorted(
        p for p in IMAGE_DIR.iterdir() if p.suffix.lower() in IMAGE_EXTENSIONS
    )
    done = load_done(OUTPUT_FILE)
    todo = [p for p in image_paths if str(p) not in done]
    print(f"{len(image_paths)} images found, {len(done)} already done, {len(todo)} to go")

    # Load the model once, outside the loop
    model = lms.llm(MODEL_NAME)

    results = []
    with OUTPUT_FILE.open("a", encoding="utf-8") as out:
        for i, image_path in enumerate(todo, start=1):
            try:
                image_handle = lms.prepare_image(str(image_path))

                # NEW chat for every image: no history carries over between images
                chat = lms.Chat()
                chat.add_user_message(PROMPT, images=[image_handle])

                prediction = model.respond(chat, config={"temperature": 0.2})
                record = {"image": str(image_path), "response": prediction.content}
            except Exception as e:
                record = {"image": str(image_path), "error": str(e)}

            results.append(record)
            # Write immediately so a crash doesn't lose earlier results
            out.write(json.dumps(record, ensure_ascii=False) + "\n")
            out.flush()
            print(f"[{i}/{len(todo)}] {image_path.name}")

    print(f"Done. Results in {OUTPUT_FILE}")
    return results


if __name__ == "__main__":
    main()
