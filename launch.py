import gradio as gr
from prefix_func import add_prefix

app = gr.Interface(
    fn=add_prefix,
    inputs=[gr.TextArea(label="入力")],
    outputs=[gr.TextArea(label="出力")],
)
app.launch(share=False)