import gradio as gr

from agent import agent


WELCOME = "Hi! I’m your shop assistant. Ask me the price of anything 🙂"
SUGGESTIONS = [
    "How much are the shoes?",
    "Is the hat cheaper than the shorts?",
    "Do you sell laptops?",
    "Hi! What can you do?",
    "What’s your return policy?",
]

CSS = """
:root {
  --ink: #20251f;
  --muted: #748071;
  --green: #63bd32;
  --green-bright: #83d83e;
  --green-deep: #328844;
  --green-shadow: #28743a;
  --cream: #fff9f2;
  --line: #e9ddce;
}
body, .gradio-container {
  background: #f5f0e8 !important;
  color: var(--ink);
  font-family: 'Segoe UI', sans-serif !important;
}
.gradio-container { max-width: 1600px !important; }
main {
  max-width: 1540px;
  margin: 12px auto 10px;
  padding: 0 !important;
  overflow: hidden;
  border: 3px solid #25251f;
  border-radius: 28px;
  background: var(--cream);
  box-shadow: 0 10px 0 rgba(43, 35, 25, .12), 0 26px 48px rgba(58, 46, 31, .12);
}
.shop-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 18px;
  min-height: 78px;
  padding: 16px 30px;
  color: #fff;
  background: linear-gradient(110deg, #7bd63d 0%, #58bd35 56%, #319c4a 100%);
}
.shop-brand { display: flex; align-items: center; gap: 15px; }
.shop-icon {
  display: grid;
  width: 44px;
  height: 44px;
  place-items: center;
  border: 1px solid rgba(255,255,255,.3);
  border-radius: 14px;
  background: rgba(255,255,255,.15);
  font-size: 23px;
}
.shop-brand h1 {
  margin: 0;
  color: #fff;
  font: 800 24px/1.2 'Segoe UI', sans-serif;
  letter-spacing: -.5px;
}
.shop-brand p { margin: 4px 0 0; color: rgba(255,255,255,.86); font-size: 13px; }
.live-pill {
  padding: 9px 14px;
  border: 1px solid rgba(255,255,255,.3);
  border-radius: 12px;
  background: rgba(255,255,255,.16);
  color: #fff;
  font-family: Consolas, monospace;
  font-size: 13px;
  font-weight: 700;
}
#chat-area {
  min-height: 380px;
  padding: 20px 24px 12px !important;
  background: var(--cream);
}
#shop-chat {
  height: 360px !important;
  border: 0 !important;
  background: transparent !important;
}
#shop-chat .bubble-wrap,
#shop-chat .wrapper { background: transparent !important; }
#shop-chat .top-panel { display: none !important; }
#shop-chat .message {
  border: 1px solid var(--line) !important;
  border-radius: 18px !important;
  box-shadow: 0 2px 0 rgba(81, 64, 42, .04);
  font-size: 16px !important;
  line-height: 1.55 !important;
}
#shop-chat .message.bot {
  background: #fff !important;
  color: var(--ink) !important;
}
#shop-chat .message.user {
  background: #e8f7df !important;
  color: #253324 !important;
}
#shop-chat .message *,
#shop-chat .message p,
#shop-chat .message strong,
#shop-chat .message li { color: inherit !important; }
#composer {
  gap: 12px !important;
  align-items: stretch !important;
  padding: 18px 20px !important;
  border-top: 1px solid var(--line);
  background: #fffdfa;
}
#question {
  border: 1px solid #e8d9c8 !important;
  border-radius: 15px !important;
  background: var(--cream) !important;
}
#question textarea {
  min-height: 62px !important;
  padding: 16px 19px !important;
  border: 0 !important;
  border-radius: 15px !important;
  background: var(--cream) !important;
  color: var(--ink) !important;
  font-size: 17px !important;
}
#question textarea:focus {
  border-color: #83d85a !important;
  box-shadow: 0 0 0 3px #63bd321a !important;
}
#send {
  min-width: 106px !important;
  min-height: 66px !important;
  border: 0 !important;
  border-radius: 15px !important;
  background: linear-gradient(140deg, #70cf3b, #42aa3d) !important;
  box-shadow: 0 3px 0 var(--green-shadow) !important;
  color: #fff !important;
  font: 700 17px 'Segoe UI', sans-serif !important;
  transition: filter .16s ease, transform .16s ease !important;
}
#send:hover { filter: brightness(1.05); transform: translateY(-1px); }
#suggestions {
  gap: 9px !important;
  margin: 0 auto 8px !important;
  max-width: 1540px;
}
#suggestions button {
  min-height: 48px !important;
  border: 1px solid #e9dece !important;
  border-radius: 15px !important;
  background: #fffaf1 !important;
  box-shadow: 0 3px 0 #e8ddce !important;
  color: var(--ink) !important;
  font-size: 14px !important;
  font-weight: 650 !important;
  transition: transform .16s ease, box-shadow .16s ease !important;
}
#suggestions button:hover {
  transform: translateY(-2px);
  border-color: #b7dca5 !important;
  box-shadow: 0 5px 12px rgba(77, 121, 61, .14) !important;
}
@media (max-width: 760px) {
  main { margin: 8px; border-radius: 20px; }
  .shop-header { min-height: 68px; padding: 13px 16px; }
  .shop-brand h1 { font-size: 19px; }
  .shop-brand p { font-size: 11px; }
  .live-pill { padding: 7px 9px; font-size: 10px; }
  #chat-area { min-height: 340px; padding: 12px 10px !important; }
  #shop-chat { height: 320px !important; }
  #composer { padding: 12px !important; gap: 8px !important; }
  #question textarea { min-height: 54px !important; font-size: 15px !important; }
  #send { min-width: 76px !important; min-height: 58px !important; }
  #suggestions { flex-wrap: wrap !important; padding: 0 8px; }
  #suggestions button { min-height: 42px !important; font-size: 12px !important; }
}
"""


def respond(message, history):
    message = message.strip()
    if not message:
        return history, ""

    history = list(history or [])
    history.extend(
        [
            {"role": "user", "content": message},
            {"role": "assistant", "content": agent(message)},
        ]
    )
    return history, ""


with gr.Blocks(title="Smart Shop Assistant") as demo:
    gr.HTML(
        """
        <header class="shop-header">
          <div class="shop-brand">
            <div class="shop-icon">🛍️</div>
            <div>
              <h1>Smart Shop Assistant</h1>
              <p>Find the right thing, at just the right price.</p>
            </div>
          </div>
          <div class="live-pill">✦ &nbsp; LIVE DEMO</div>
        </header>
        """
    )

    with gr.Column(elem_id="chat-area"):
        chat = gr.Chatbot(
            value=[{"role": "assistant", "content": WELCOME}],
            show_label=False,
            elem_id="shop-chat",
            height=360,
            layout="bubble",
            buttons=[],
            feedback_options=None,
        )

    with gr.Row(elem_id="composer"):
        question = gr.Textbox(
            placeholder="e.g. How much are the shoes?",
            show_label=False,
            lines=1,
            max_lines=3,
            elem_id="question",
            container=False,
            scale=10,
        )
        send = gr.Button("Send", variant="primary", elem_id="send", scale=0)

    with gr.Row(elem_id="suggestions"):
        suggestion_buttons = [
            gr.Button(suggestion, size="sm") for suggestion in SUGGESTIONS
        ]

    send.click(respond, inputs=[question, chat], outputs=[chat, question])
    question.submit(respond, inputs=[question, chat], outputs=[chat, question])
    for button, suggestion in zip(suggestion_buttons, SUGGESTIONS):
        button.click(lambda text=suggestion: text, outputs=question)

if __name__ == "__main__":
    demo.launch(theme=gr.themes.Soft(), css=CSS, share=True)
