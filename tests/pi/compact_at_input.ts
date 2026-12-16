// The pi tests' idle compaction (notes/PLAN-BRIEF-HOOK.md, mishmeret-architect's condition 4): at the prompt "go",
// while the session is idle, a compaction is run and waited for before the prompt goes on - pi's print mode sends a
// typed "/compact" to the model as text, so this is how a test compacts an idle session.
export default function (pi: any) {
  pi.on("input", async (event: any, ctx: any) => {
    if (event.text === "go") await new Promise((done) => ctx.compact({ onComplete: done, onError: done }));
  });
}
