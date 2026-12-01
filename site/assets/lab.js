const reducedMotion = matchMedia('(prefers-reduced-motion: reduce)');
const circuit = document.querySelector('[data-circuit]');

if (circuit) {
  const switchButton = circuit.querySelector('button');
  const label = switchButton.querySelector('span');
  const originalLabel = label.textContent;
  switchButton.hidden = false;
  switchButton.addEventListener('click', () => {
    switchButton.disabled = true;
    circuit.classList.add('powered');
    label.textContent = switchButton.dataset.active;
    setTimeout(() => {
      circuit.classList.remove('powered');
      label.textContent = originalLabel;
      switchButton.disabled = false;
    }, reducedMotion.matches ? 550 : 2300);
  });
  if (matchMedia('(hover: hover) and (pointer: fine)').matches && !reducedMotion.matches) {
    circuit.addEventListener('pointermove', (event) => {
      const bounds = circuit.getBoundingClientRect();
      circuit.style.setProperty('--light-x', `${event.clientX - bounds.left}px`);
      circuit.style.setProperty('--light-y', `${event.clientY - bounds.top}px`);
    });
  }
}

const lab = document.querySelector('.lab');
if (lab) {
  for (const panel of lab.querySelectorAll('[role="tabpanel"]')) {
    const run = panel.querySelector('.lab-run');
    const runLabel = run.querySelector('span');
    const status = panel.querySelector('.run-status');
    const statusLabel = status.querySelector('span');
    const waiting = panel.querySelector('.lab-waiting');
    const messages = [...panel.querySelectorAll('.bubble')];
    const results = [...panel.querySelectorAll('.team-view li strong')];
    const exportButton = panel.querySelector('.lab-export');
    const outcome = panel.querySelector('.lab-outcome');

    function reset() {
      waiting.hidden = false;
      outcome.hidden = true;
      messages.forEach(message => message.hidden = true);
      results.forEach(result => {
        result.textContent = lab.dataset.queued;
        result.closest('li').dataset.state = 'queued';
      });
    }

    reset();
    run.closest('.lab-toolbar').hidden = false;
    exportButton.hidden = false;

    run.addEventListener('click', async () => {
      if (panel.dataset.state === 'running') return;
      reset();
      run.setAttribute('aria-disabled', 'true');
      runLabel.textContent = lab.dataset.running;
      statusLabel.textContent = lab.dataset.running;
      panel.dataset.state = 'running';
      waiting.hidden = true;

      for (const [index, result] of results.entries()) {
        const row = result.closest('li');
        row.dataset.state = 'active';
        result.textContent = lab.dataset.active;
        if (index === 0) messages[0].hidden = false;
        if (!reducedMotion.matches) await new Promise(resolve => setTimeout(resolve, 370));
        result.textContent = result.dataset.result;
        row.dataset.state = 'done';
        const next = messages[index];
        if (next) next.hidden = false;
      }

      panel.dataset.state = 'done';
      statusLabel.textContent = lab.dataset.done;
      runLabel.textContent = lab.dataset.again;
      run.removeAttribute('aria-disabled');
      outcome.hidden = false;
    });

    exportButton.addEventListener('click', () => {
      const rows = results.map(result => [
        result.previousElementSibling.textContent, result.dataset.result
      ]);
      const lines = [[lab.dataset.csvStep, lab.dataset.csvResult], ...rows];
      const csv = lines.map(row => row.map(value => '"' + value.replaceAll('"', '""') + '"').join(',')).join('\r\n');
      const url = URL.createObjectURL(new Blob(['\uFEFF', csv], {type: 'text/csv;charset=utf-8'}));
      const link = document.createElement('a');
      link.href = url;
      link.download = 'berkobot-workflow.csv';
      link.click();
      setTimeout(() => URL.revokeObjectURL(url), 3000);
    });
  }
}
