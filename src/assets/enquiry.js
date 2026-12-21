async function submitEnquiry(endpoint, data) {
  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), 15000);
  try {
    const response = await fetch(endpoint, {
      method: 'POST', body: new URLSearchParams(data), signal: controller.signal
    });
    if (response.status === 408 || response.status === 504) return 'unconfirmed';
    if (!response.ok) return 'rejected';
    const result = await response.json();
    return result?.ok === true && result.accepted === true ? 'accepted' : 'rejected';
  } catch (error) {
    return error.name === 'SyntaxError' ? 'rejected' : 'unconfirmed';
  } finally {
    clearTimeout(timer);
  }
}

function showRecovery(form, fields, first, state, subject, message, whatsapp) {
  const panel = document.getElementById('recovery');
  const status = document.getElementById('enquiry-status');
  status.textContent = state === 'unconfirmed'
    ? 'We couldn’t confirm whether your enquiry was submitted. Please contact us before trying again.'
    : 'We couldn’t submit your enquiry. Please try again or email us directly.';
  document.getElementById('enquiry-email').href = 'mailto:safelineelectricals@gmail.com?subject='
    + encodeURIComponent(subject) + '&body=' + encodeURIComponent(message);
  document.getElementById('enquiry-wa').href = whatsapp;
  fields.hidden = true;
  panel.hidden = false;
  function restore() {
    panel.hidden = true;
    fields.hidden = false;
  }
  document.getElementById('revise').onclick = () => { restore(); first.focus(); };
  document.getElementById('retry').onclick = () => { restore(); form.requestSubmit(); };
  status.focus({preventScroll:true});
  panel.scrollIntoView({block:'center',behavior:'instant'});
}
