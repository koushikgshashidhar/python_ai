import gradio as gr

from summarizer import summarize


SAMPLES = {
    "🚀 Startup story": (
        "A small team of engineers has launched Loop, a neighborhood delivery "
        "service that groups local orders into a single electric-vehicle trip. "
        "The pilot now serves 40 independent shops across three districts. "
        "Customers get same-day delivery, while merchants avoid marketplace "
        "commissions and keep their customer relationships. Loop plans to add "
        "reusable packaging and expand to two nearby cities this summer."
    ),
    "📰 News brief": (
        "Researchers testing a new heat-reflective coating on city rooftops "
        "reported indoor temperature reductions of up to 3 degrees Celsius "
        "during a six-week trial. The coating uses widely available materials "
        "and can be applied without replacing existing roofs. The team says "
        "larger studies are needed to measure long-term performance and "
        "maintenance costs before recommending city-wide adoption."
    ),
    "✍️ Personal blog": (
        "I started taking the long way home twice a week. It adds fifteen "
        "minutes, but I notice the neighborhood changing: the bakery's new "
        "blue awning, the old tree finally in bloom, the same dog waiting "
        "outside the bookshop. I used to think a useful walk had to get me "
        "somewhere. Now I think the point is to arrive a little more awake."
    ),
}

PERSONALITIES = ["😊 Friendly", "😏 Snarky", "🧒 Explain like I'm 5", "💼 Professional"]

CSS = """
:root {
  --ink: #292b39;
  --muted: #777987;
  --green: #63bd32;
  --green-dark: #318b3a;
  --cream: #fff9f3;
  --line: #eee5dc;
}
body, .gradio-container {
  background: #f6f2ec !important;
  color: var(--ink);
  font-family: 'Segoe UI', sans-serif !important;
}
.gradio-container { max-width: 1440px !important; }
main {
  max-width: 1390px;
  margin: 24px auto;
  padding: 0 !important;
  overflow: hidden;
  border: 1px solid rgba(47, 42, 37, .08);
  border-radius: 24px;
  background: #fff;
  box-shadow: 0 24px 60px rgba(70, 53, 38, .11), 0 4px 10px rgba(70, 53, 38, .06);
}
main .app-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 20px;
  padding: 24px 34px;
  color: white;
  background: linear-gradient(110deg, #7bd63d 0%, #58bd35 58%, #319c4a 100%);
}
.brand { display: flex; align-items: center; gap: 14px; }
.brand-mark {
  display: grid;
  width: 44px;
  height: 44px;
  place-items: center;
  border: 1px solid rgba(255,255,255,.32);
  border-radius: 15px;
  background: rgba(255,255,255,.16);
  font-size: 23px;
}
.brand h1 {
  margin: 0;
  color: #fff;
  font: 800 24px/1.2 'Segoe UI', sans-serif;
  letter-spacing: -.7px;
}
.brand p { margin: 4px 0 0; color: rgba(255,255,255,.84); font-size: 13px; }
.live-pill {
  padding: 9px 14px;
  border: 1px solid rgba(255,255,255,.25);
  border-radius: 999px;
  background: rgba(255,255,255,.14);
  color: white;
  font-size: 12px;
  font-weight: 700;
  letter-spacing: .3px;
}
#workspace { gap: 0 !important; align-items: stretch !important; }
#composer, #result-pane { padding: 30px 32px 32px !important; }
#composer { background: var(--cream); border-right: 1px solid var(--line); }
#result-pane { background: #fff; }
#composer .form {
  border-color: transparent !important;
  background: transparent !important;
  color: var(--ink) !important;
}
.section-eyebrow {
  margin: 0 0 12px;
  color: #9a7766;
  font-size: 11px;
  font-weight: 700;
  letter-spacing: 1.15px;
  text-transform: uppercase;
}
.section-title {
  margin: 0 0 5px;
  color: var(--ink);
  font: 700 17px 'Segoe UI', sans-serif;
}
.section-hint { margin: 0 0 18px; color: var(--muted); font-size: 13px; }
.sample-row { gap: 9px !important; margin: 0 0 20px !important; }
.sample-row button {
  min-height: 43px !important;
  border: 1px solid #eee3d7 !important;
  border-radius: 13px !important;
  background: #fff !important;
  box-shadow: 0 2px 0 #e8ded3 !important;
  color: #393847 !important;
  font-size: 13px !important;
  font-weight: 700 !important;
  transition: transform .16s ease, box-shadow .16s ease !important;
}
.sample-row button:hover { transform: translateY(-2px); box-shadow: 0 5px 12px #e8ded3 !important; }
#article-input { background: transparent !important; }
#article-input textarea {
  min-height: 190px !important;
  border: 1px solid #eadfd3 !important;
  border-radius: 15px !important;
  background: #fffdfa !important;
  color: var(--ink) !important;
  font-size: 15px !important;
  line-height: 1.65 !important;
}
#article-input textarea:focus { border-color: #83d85a !important; box-shadow: 0 0 0 3px #63bd321a !important; }
#personality {
  margin-top: 21px;
  border: 0 !important;
  background: transparent !important;
  padding: 0 !important;
}
#personality label { font-weight: 600 !important; }
#personality .wrap {
  gap: 9px !important;
  background: transparent !important;
}
#personality label {
  border: 0 !important;
  background: transparent !important;
  color: var(--ink) !important;
}
#personality input { accent-color: var(--green); }
#personality label span {
  border: 1px solid #eee3d7 !important;
  border-radius: 12px !important;
  background: #fff !important;
  box-shadow: 0 2px 0 #e8ded3 !important;
  color: var(--ink) !important;
  padding: 9px 13px !important;
}
#personality label:has(input:checked) span {
  border-color: var(--green) !important;
  background: var(--green) !important;
  box-shadow: 0 2px 0 var(--green-dark) !important;
  color: #fff !important;
}
#summarize {
  min-height: 54px !important;
  margin-top: 23px !important;
  border: 0 !important;
  border-radius: 14px !important;
  background: linear-gradient(100deg, #70cf3b, #42aa3d) !important;
  box-shadow: 0 3px 0 #2d8736 !important;
  color: #fff !important;
  font: 700 16px 'Segoe UI', sans-serif !important;
  transition: filter .16s ease, transform .16s ease !important;
}
#summarize:hover { filter: brightness(1.04); transform: translateY(-1px); }
#summary-output {
  min-height: 310px;
  padding: 23px 24px !important;
  border: 1px solid #eee4da;
  border-radius: 17px;
  background: #fffaf4;
  color: #393847;
  line-height: 1.75;
}
#summary-output,
#summary-output * { color: #202124 !important; }
#summary-output p:first-child { margin-top: 0; }
.result-meta {
  display: flex;
  align-items: center;
  gap: 8px;
  margin-top: 16px;
  color: #96939a;
  font-size: 12px;
}
.result-dot { width: 7px; height: 7px; border-radius: 50%; background: #64bd8b; }
.app-footer {
  display: flex;
  justify-content: space-between;
  gap: 12px;
  padding: 15px 32px;
  border-top: 1px solid #f1ece6;
  color: #99949a;
  font-size: 11px;
}
@media (max-width: 760px) {
  main { margin: 10px auto; border-radius: 18px; }
  main .app-header { padding: 19px 20px; }
  .brand h1 { font-size: 19px; }
  #composer, #result-pane { padding: 24px 20px !important; }
  #composer { border-right: 0; border-bottom: 1px solid var(--line); }
  .sample-row { flex-wrap: wrap !important; }
  .app-footer { padding: 14px 20px; flex-direction: column; }
}
"""

with gr.Blocks(
    title="AI Website Summarizer",
    elem_id="app-shell",
) as demo:
    gr.HTML(
        """
        <header class="app-header">
          <div class="brand">
            <div class="brand-mark">✦</div>
            <div>
              <h1>AI Website Summarizer</h1>
              <p>Big ideas, made beautifully brief.</p>
            </div>
          </div>
          <div class="live-pill">✦ &nbsp; YOUR READING SIDEKICK</div>
        </header>
        """
    )

    with gr.Row(elem_id="workspace"):
        with gr.Column(scale=1, elem_id="composer"):
            gr.HTML(
                """
                <p class="section-eyebrow">01 &nbsp; / &nbsp; Add your source</p>
                <h2 class="section-title">Start with a story</h2>
                <p class="section-hint">Try a sample, paste an article, or drop in a website URL.</p>
                """
            )
            with gr.Row(elem_classes=["sample-row"]):
                sample_buttons = [
                    gr.Button(label, size="sm") for label in SAMPLES
                ]

            article_input = gr.Textbox(
                label="Article or URL",
                placeholder="Paste an article, a few paragraphs, or a website URL...",
                lines=8,
                max_lines=12,
                elem_id="article-input",
                show_label=False,
            )

            gr.HTML(
                """
                <p class="section-eyebrow" style="margin-top:22px">02 &nbsp; / &nbsp; Pick a voice</p>
                """
            )
            personality = gr.Radio(
                choices=PERSONALITIES,
                value=PERSONALITIES[0],
                label="Summary style",
                show_label=False,
                elem_id="personality",
            )
            summarize_button = gr.Button(
                "✦  Summarize this for me",
                variant="primary",
                elem_id="summarize",
            )

        with gr.Column(scale=1, elem_id="result-pane"):
            gr.HTML(
                """
                <p class="section-eyebrow">Your takeaway</p>
                <h2 class="section-title">The short version</h2>
                <p class="section-hint">The useful bits, without the scroll.</p>
                """
            )
            summary_output = gr.Markdown(
                "*Your summary will appear here. Pick a sample or paste something to get started.*",
                elem_id="summary-output",
            )
            gr.HTML(
                """
                <div class="result-meta">
                  <span class="result-dot"></span>
                  <span>Ready when you are</span>
                </div>
                """
            )

    gr.HTML(
        """
        <footer class="app-footer">
          <span>Made for curious minds and busy days.</span>
          <span>Your content is only used to create your summary.</span>
        </footer>
        """
    )

    for button, sample_text in zip(sample_buttons, SAMPLES.values()):
        button.click(lambda text=sample_text: text, outputs=article_input)

    summarize_button.click(
        fn=summarize,
        inputs=[article_input, personality],
        outputs=summary_output,
    )
    article_input.submit(
        fn=summarize,
        inputs=[article_input, personality],
        outputs=summary_output,
    )

if __name__ == "__main__":
    demo.launch(theme=gr.themes.Soft(), css=CSS, share=True)
