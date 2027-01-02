// Copy the sentence for the AI, then show where to paste it. Browsers inside chat apps may refuse the first method.
async function copyText(text) {
  try { await navigator.clipboard.writeText(text); return true; } catch {}
  const box = document.createElement('textarea');
  box.value = text; box.style.position = 'fixed'; box.style.opacity = '0';
  document.body.append(box); box.select();
  const copied = document.execCommand('copy');
  box.remove();
  return copied;
}
for (const button of document.querySelectorAll('.copy')) {
  button.addEventListener('click', async () => {
    const next = document.getElementById(button.getAttribute('aria-controls'));
    const copied = await copyText(next.querySelector('blockquote').textContent);
    next.querySelector('.status').textContent = copied
      ? '在 AI 開一個新對話，貼上後送出：' : '這個瀏覽器不能自動複製。請長按下面的文字複製，再到 AI 貼上：';
    button.textContent = copied ? '已複製' : '請自己複製';
    button.classList.toggle('done', copied);
    next.hidden = false;
  });
}
