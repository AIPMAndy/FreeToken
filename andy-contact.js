(() => {
  const section = document.querySelector('.andy-contact');
  if (!section) return;
  const button = section.querySelector('button');
  const code = section.querySelector('code');
  const status = section.querySelector('[role=status]');
  const en = document.documentElement.lang.startsWith('en');
  if (en) {
    section.querySelector('span').textContent = 'WeChat';
    button.textContent = 'Copy WeChat ID';
    section.querySelector('.andy-personal').textContent = 'Andy’s website ↗';
    section.querySelector('.andy-company').textContent = 'Company website ↗';
  }
  button.addEventListener('click', async () => {
    status.textContent = '';
    try {
      await navigator.clipboard.writeText(code.textContent);
      status.textContent = en ? 'WeChat ID copied' : '已复制微信号';
    } catch {
      const range = document.createRange();
      range.selectNodeContents(code);
      const selection = window.getSelection();
      selection.removeAllRanges();
      selection.addRange(range);
      status.textContent = en ? 'Copy the selected ID manually' : '请手动复制选中的微信号';
    }
  });
})();
