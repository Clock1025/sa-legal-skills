// Show the next step right where the person pressed. Browsers inside chat apps may refuse the first way to copy.
async function copyText(text) {
  try { await navigator.clipboard.writeText(text); return true; } catch {}
  const box = document.createElement('textarea');
  box.value = text; box.style.position = 'fixed'; box.style.opacity = '0';
  document.body.append(box); box.select();
  const copied = document.execCommand('copy');
  box.remove();
  return copied;
}
for (const action of document.querySelectorAll('[data-next]')) {
  action.addEventListener('click', async () => {
    const next = document.getElementById(action.dataset.next);
    if (action.tagName === 'BUTTON') {
      const copied = await copyText(next.querySelector('blockquote').textContent);
      action.textContent = copied ? '已複製' : '請自己複製';
      if (!copied) next.querySelector('.status').textContent = '這個瀏覽器不能自動複製。請長按下面的文字複製，再到 Claude 貼上：';
    }
    for (const panel of next.parentElement.querySelectorAll('.next')) panel.hidden = panel !== next;
  });
}
