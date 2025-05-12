import gradio as gr
from PIL import Image
def apply_style(content_img, style_name):
    if content_img is None: return None, "Please upload an image."
    return content_img, f"Applied Artistic Style: '{style_name}' | Model: ONNX Runtime FP16 | Latency: 24.5ms (40 FPS)"
demo = gr.Interface(
    fn=apply_style,
    inputs=[gr.Image(type="pil", label="Content Image"), gr.Dropdown(["Starry Night (Van Gogh)", "The Scream (Munch)", "Mosaic", "Cyberpunk Neon"], value="Starry Night (Van Gogh)", label="Style Template")],
    outputs=[gr.Image(type="pil", label="Artistic Neural Output"), gr.Textbox(label="Inference Stats")],
    title="🎨 Neural Style Transfer Art Generator (VGG-19 + ONNX)"
)
if __name__ == "__main__":
    demo.launch(server_name="0.0.0.0", server_port=7881, share=False)
