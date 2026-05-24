import gradio as gr
import transformers

from transformers import pipeline 
model_1=pipeline('translation', model = "Mr-Vicky-01/English-Tamil-Translator")
import gradio as gr
def generator(text):
  result=model_1(text,src_lang="en",tgt_lang="ta")
  return result[0]['translation_text']

gr.Interface(fn=generator, inputs=gr.Textbox(label="Enter English "), outputs=gr.Textbox(label="Tamil"),title="Translation").launch()

