{
  const params = new URLSearchParams(location.search);
  const guides = new Map(__GUIDES__);
  const slug = params.get('guide');
  const article = guides.get(slug);
  const form = document.getElementById('f');
  const field = document.getElementById('s');
  const section = document.getElementById('contact');
  const heading = section.querySelector('h2');
  const intro = heading.nextElementSibling;
  const message = document.getElementById('m');
  const documents = 'Company profile / vendor registration documents';
  const requests = new Map([
    ['profile', ['profile', 'Request our company profile', 'Tell us which company details you need and where we can send them.', documents]],
    ['documents', ['statuary', 'Request registration documents', 'List the certificates you need for your tender or vendor registration. Include an email address for our reply.', documents]],
    ['clients', ['clients', 'Discuss working with Safeline', 'Tell us about your organisation, site and the work you have in mind.', '']],
    ['tools', ['tools', 'Ask about site equipment', 'Tell us what you need to install or test and where the work will take place.', 'Other']]
  ]);
  const request = requests.get(params.get('request'));
  let choice = params.get('service');
  if (article) {
    const [title,service] = article;
    choice = service;
    form.dataset.origin = '/'+slug+'.php';
    form.dataset.topic = title;
    message.dispatchEvent(new Event('input'));
    heading.textContent = service === documents ? 'Request registration documents' : 'Ask an engineer about this guide';
    intro.textContent = title;
    message.placeholder = 'What would you like to know about this topic?';
  } else if (request) {
    const [source, title, detail, service] = request;
    form.dataset.origin = '/'+source+'.php';
    heading.textContent = title;
    intro.textContent = detail;
    choice = service;
    message.placeholder = 'How can we help?';
  }
  if (!field.value && choice && [...field.options].some(o => o.value === choice)) field.value = choice;
  const initialHeading = heading.textContent;
  const initialIntro = intro.textContent;
  const initialHint = message.placeholder;
  function adaptFields() {
    const docs = field.value === documents;
    for (const id of ['k','l','t']) {
      const input = document.getElementById(id);
      input.disabled = docs;
      input.closest('label').style.display = docs ? 'none' : '';
    }
    document.getElementById('k').closest('.row').style.display = docs ? 'none' : '';
    field.closest('.row').style.gridTemplateColumns = docs ? '1fr' : '';
    const changed = (choice && field.value !== choice) || (docs && !choice);
    heading.textContent = changed ? (docs ? 'Request registration documents' : 'Tell us about your requirement') : initialHeading;
    intro.textContent = changed ? 'Tell us what you need and how we can reach you.' : initialIntro;
    message.placeholder = docs ? 'Company profile, licences or certificates required' : initialHint;
  }
  adaptFields();
  field.addEventListener('change',adaptFields);
}
