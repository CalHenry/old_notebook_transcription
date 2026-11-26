# OCR of an old notebook

I came accross an old family handwrittend notebook from the years 1915-1916.

Instead of spending hours transcripbing it, I decided to test the capabilities of a Vision Langauge Model (VLM).
A VLM has:
- one major avantage over traditionnal OCR: No to very limited image processing needed
- one limiting factor: Hardware (RAM or VRAM)
- one potentially problematic feature: interpretation and not being a 100% reliable transcription of the text


A few tests returned very good results. The VLM understand the words better than me and return a statisfactory output.
The model did struggle with the handwritting style of the author for a few elements:
- proper nouns (city names for ex)
- abreviations
- numbers
- edits or scribbles
- capital letters
- punctuation

In conclusion, the model produced a good transcription that needed to be corrected. The meaning and the shape of the text was almost 100% there. But for a 1:1 transcription, it requires human corrections.

## Stack

- Model: [Qwen3-VL-8B-Instruct_4bit](https://huggingface.co/mlx-community/Qwen3-VL-8B-Instruct-4bit)

 - LMStudio instead of MLX-VLM because the lmstudio engine is built on top of MLX-VLM and returns the same performances with better default settings.


## Example

Below a sample of one of the pages with the direct transcription from Qwen:


<img src="example/page_example.jpg" alt="markdown language" width="600">


"Le 21, vers 3 heures, nous sommes arrivés à Dijon. Dans cette gare nous avons changé de train et transporté tout notre matériel dans un convoi se dirigeant vers St. G. Cille. Notre voyage s'est poursuivi sans incident jusqu'à cette dernière gare où nous sommes arrivés à la pointe du jour. Dans les champs nous avons com- mencé à voir, dresser debout, des tas de pêchés des houblonnieres. Le train s'est arrêté pendant une heure environ, nous sommes descendus sur le quai, mais il ne faisait pas chaud. Le vent du nord souf- flait comme le jour avant et en plus il tombait quelque peu de neige. Là nous avons été informés que nous ne touchions pas encore le but de notre voyage. Devant. Faire partie de la Prévôté de la 1ère Armée nous nous sommes acheminés vers Signy ou Barroir où cette armée était en formation. Nous avons continué le voyage dans le même train, jusqu'à bulmont. Chalindrey où nous sommes arrivés vers 7 heures. Dans cette gare nous avons eu 1 h/2 d'arrêt et avons, encore une fois de plus, changé de train. Nous nous sommes embarqués dans une voiture de 3e classe, nous allions désormais voyager sur le réseau des Chemins de fer de l'Est. Dans le com- partiment voisin de celui que nous occupions se"
