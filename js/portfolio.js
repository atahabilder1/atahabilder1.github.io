(() => {
  const nav = document.querySelector('#site-nav');
  const navLinks = [...nav.querySelectorAll('a[href^="#"]')];
  const sections = navLinks.map(link => document.querySelector(link.hash));
  nav.querySelectorAll('a:not([href^="#"])').forEach(link => link.addEventListener('click', () => closeMenu()));
  const menu = document.querySelector('.menu');
  const downloads = document.querySelector('.downloads');
  function closeMenu(restoreFocus = false) {
    nav.classList.remove('open');
    menu.setAttribute('aria-expanded', 'false');
    if (restoreFocus) menu.focus();
  }
  menu.addEventListener('click', () => {
    const open = nav.classList.toggle('open');
    menu.setAttribute('aria-expanded', String(open));
    if (open) downloads.open = false;
  });
  navLinks.forEach((link, index) => link.addEventListener('click', () => {
    if (nav.classList.contains('open')) {
      sections[index].tabIndex = -1;
      sections[index].focus({ preventScroll: true });
      closeMenu();
    }
  }));
  downloads.addEventListener('toggle', () => {
    if (downloads.open) closeMenu();
  });
  document.addEventListener('click', event => {
    if (!downloads.contains(event.target)) downloads.open = false;
  });
  document.addEventListener('keydown', event => {
    if (event.key !== 'Escape' || document.querySelector('dialog[open]')) return;
    if (nav.classList.contains('open')) closeMenu(true);
    if (downloads.open) {
      downloads.open = false;
      downloads.querySelector('summary').focus();
    }
  });

  let scheduled = false;
  function updateNavigation() {
    scheduled = false;
    const threshold = document.querySelector('.top').offsetHeight + 74;
    const nearEnd = window.scrollY > 0 && window.scrollY + window.innerHeight >= document.documentElement.scrollHeight - 3;
    const active = nearEnd ? sections.at(-1) : [...sections].reverse().find(section => section.getBoundingClientRect().top <= threshold);
    navLinks.forEach((link, index) => {
      if (sections[index] === active) link.setAttribute('aria-current', 'location');
      else link.removeAttribute('aria-current');
    });
  }
  function scheduleNavigation() {
    if (scheduled) return;
    scheduled = true;
    requestAnimationFrame(updateNavigation);
  }
  window.addEventListener('scroll', scheduleNavigation, { passive: true });
  window.addEventListener('resize', scheduleNavigation);
  document.addEventListener('toggle', scheduleNavigation, true);
  updateNavigation();

  const theme = document.querySelector('.theme');
  const preference = matchMedia('(prefers-color-scheme: dark)');
  let stored;
  try { stored = localStorage.getItem('portfolio-theme'); } catch {}
  function setTheme(value) {
    const dark = value === 'dark';
    document.documentElement.dataset.theme = dark ? 'dark' : 'light';
    theme.setAttribute('aria-pressed', String(dark));
    theme.title = dark ? 'Switch to light theme' : 'Switch to dark theme';
  }
  setTheme(stored || (preference.matches ? 'dark' : 'light'));
  preference.addEventListener('change', event => {
    if (!stored) setTheme(event.matches ? 'dark' : 'light');
  });
  theme.addEventListener('click', () => {
    stored = document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark';
    setTheme(stored);
    try { localStorage.setItem('portfolio-theme', stored); } catch {}
  });

  // Homepage: the big name is already on screen, so the header name appears only after scrolling past it.
  const heroName = document.querySelector('#name');
  const header = document.querySelector('.top');
  if (heroName && 'IntersectionObserver' in window) {
    header.dataset.hero = '';
    new IntersectionObserver(([entry]) => header.classList.toggle('past-hero', !entry.isIntersecting), { rootMargin: `-${header.offsetHeight}px 0px 0px 0px` }).observe(heroName);
  }

  // Back-to-top button, shown once the reader is well down the page.
  const toTop = document.createElement('button');
  toTop.type = 'button';
  toTop.className = 'to-top';
  toTop.setAttribute('aria-label', 'Back to top');
  toTop.textContent = '↑';
  toTop.hidden = true;
  document.body.append(toTop);
  toTop.addEventListener('click', () => {
    window.scrollTo({ top: 0, behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
    document.querySelector('.brand').focus({ preventScroll: true });
  });
  const updateToTop = () => { toTop.hidden = window.scrollY < window.innerHeight * 1.5; };
  window.addEventListener('scroll', updateToTop, { passive: true });
  updateToTop();

  // Everything below belongs to the homepage sections; blog pages stop here.
  if (!document.querySelector('#pub-list')) return;

  const publicationList = document.querySelector('#pub-list');
  const publications = [...publicationList.children];
  const pubFilters = [...document.querySelectorAll('[data-filter]')];
  const sort = document.querySelector('#pub-sort');
  const pubMore = document.querySelector('#pub-more');
  const pubStatus = document.querySelector('#pub-status');
  let showPublications = false;

  function updatePublications() {
    const filtering = pubFilters.some(filter => filter.value) || sort.value === 'asc';
    const ordered = [...publications].sort((a, b) => {
      if (!a.dataset.year || !b.dataset.year) return Number(Boolean(b.dataset.year)) - Number(Boolean(a.dataset.year));
      return (Number(a.dataset.year) - Number(b.dataset.year)) * (sort.value === 'asc' ? 1 : -1);
    });
    ordered.forEach(item => {
      const matches = pubFilters.every(filter => !filter.value || item.dataset[filter.dataset.filter] === filter.value);
      item.hidden = !matches || (!filtering && !showPublications && item.dataset.featured !== 'true');
    });
    // Preserve the curated selection order when filters are reset.
    publicationList.append(...(filtering || showPublications ? ordered : publications));
    const count = publications.filter(item => !item.hidden).length;
    pubStatus.textContent = count ? `${count} publications shown.` : 'No publications match these filters.';
    pubStatus.classList.toggle('sr', count > 0);
    pubMore.hidden = filtering || publications.every(item => item.dataset.featured === 'true');
    pubMore.setAttribute('aria-expanded', String(showPublications));
    pubMore.textContent = showPublications ? 'Show Selected Publications' : 'Show All Publications';
    scheduleNavigation();
  }
  pubFilters.concat(sort).forEach(filter => filter.addEventListener('change', updatePublications));
  pubMore.addEventListener('click', () => {
    showPublications = !showPublications;
    updatePublications();
  });

  publicationList.addEventListener('click', async event => {
    const button = event.target.closest('.copy-bib');
    if (!button) return;
    const citation = button.nextElementSibling.content.textContent;
    try {
      await navigator.clipboard.writeText(citation);
      button.textContent = 'Copied';
      setTimeout(() => { button.textContent = 'Copy BibTeX'; }, 1600);
    } catch {
      const heading = document.createElement('h3');
      heading.id = 'dialog-title';
      heading.textContent = 'BibTeX citation';
      const field = document.createElement('textarea');
      field.value = citation;
      field.readOnly = true;
      field.rows = 12;
      field.style.width = '100%';
      field.setAttribute('aria-label', 'BibTeX citation');
      openDialog(button, heading, field);
      field.select();
    }
  });

  const projects = [...document.querySelectorAll('.project-card')];
  const categories = [...document.querySelectorAll('.project-filters button')];
  const projectMore = document.querySelector('#project-more');
  const projectStatus = document.querySelector('#project-status');
  let category = '';
  let showProjects = false;
  // Words that describe a card: its category and tags, roughly stemmed ("LLMs" matches "LLM agents").
  const words = item => new Set([item.dataset.category, ...[...item.querySelectorAll('.tags li')].map(li => li.textContent)]
    .join(' ').toLowerCase().split(/[^a-z0-9]+/).filter(word => word.length > 2 && !['and', 'the', 'security'].includes(word)).map(word => word.replace(/s$/, '')));
  const projectWords = new Map(projects.map(item => [item, words(item)]));
  const MIN_SHOWN = 3;
  function updateProjects() {
    let count = 0;
    let related = 0;
    projects.forEach(item => { item.style.order = ''; item.removeAttribute('data-related'); });
    if (category) {
      // Matching projects first, then the closest others, so a filter always shows at least three.
      const matches = projects.filter(item => item.dataset.category === category);
      const target = new Set([category.toLowerCase().split(/[^a-z0-9]+/), ...matches.map(item => [...projectWords.get(item)])].flat().map(word => word.replace(/s$/, '')));
      const others = projects.filter(item => !matches.includes(item))
        .map((item, index) => ({ item, index, score: [...projectWords.get(item)].filter(word => target.has(word)).length }))
        .sort((a, b) => b.score - a.score || a.index - b.index)
        .slice(0, Math.max(0, MIN_SHOWN - matches.length))
        .map(entry => entry.item);
      const shown = [...matches, ...others];
      projects.forEach(item => {
        const position = shown.indexOf(item);
        item.hidden = position < 0;
        item.style.order = position < 0 ? '' : String(position);
        if (others.includes(item)) item.dataset.related = 'true';
      });
      count = matches.length;
      related = others.length;
    } else {
      projects.forEach((item, index) => {
        item.hidden = !showProjects && index >= 6;
        if (!item.hidden) count++;
      });
    }
    categories.forEach(button => button.setAttribute('aria-pressed', String(button.dataset.category === category)));
    projectMore.hidden = Boolean(category) || projects.length <= 6;
    projectMore.setAttribute('aria-expanded', String(showProjects));
    projectMore.textContent = showProjects ? 'Show Featured Projects' : 'Show More Projects';
    projectStatus.textContent = related ? `${count} matching ${count === 1 ? 'project' : 'projects'}, plus ${related} related.` : `${count} projects shown.`;
    scheduleNavigation();
  }
  categories.forEach(button => button.addEventListener('click', () => {
    category = button.dataset.category;
    updateProjects();
  }));
  projectMore.addEventListener('click', () => {
    showProjects = !showProjects;
    updateProjects();
  });
  updateProjects();

  // Certifications: three by default; a topic shows its matches, filled to three with others.
  const certs = [...document.querySelectorAll('.certificate')];
  const certButtons = [...document.querySelectorAll('.cert-filters button')];
  const certMore = document.querySelector('#cert-more');
  const certStatus = document.querySelector('#cert-status');
  let certTopic = '';
  let showAllCerts = false;
  function updateCerts() {
    certs.forEach(item => { item.style.order = ''; item.removeAttribute('data-related'); });
    let shown;
    if (certTopic) {
      const matches = certs.filter(item => item.dataset.topic === certTopic);
      const others = certs.filter(item => !matches.includes(item)).slice(0, Math.max(0, 3 - matches.length));
      others.forEach(item => { item.dataset.related = 'true'; });
      shown = [...matches, ...others];
      certStatus.textContent = others.length ? `${matches.length} matching, plus ${others.length} related.` : `${matches.length} certifications shown.`;
    } else {
      shown = showAllCerts ? certs : certs.slice(0, 3);
      certStatus.textContent = `${shown.length} certifications shown.`;
    }
    certs.forEach(item => {
      const position = shown.indexOf(item);
      item.hidden = position < 0;
      if (position >= 0) item.style.order = String(position);
    });
    certButtons.forEach(button => button.setAttribute('aria-pressed', String(button.dataset.topic === certTopic)));
    certMore.hidden = Boolean(certTopic) || certs.length <= 3;
    certMore.setAttribute('aria-expanded', String(showAllCerts));
    certMore.textContent = showAllCerts ? 'Show Fewer Certifications' : 'Show All Certifications';
    scheduleNavigation();
  }
  certButtons.forEach(button => button.addEventListener('click', () => { certTopic = button.dataset.topic; updateCerts(); }));
  certMore.addEventListener('click', () => { showAllCerts = !showAllCerts; updateCerts(); });
  updateCerts();

  const tabs = [...document.querySelectorAll('[role=tab]')];
  function activateTab(current) {
    tabs.forEach(tab => {
      const active = tab === current;
      tab.setAttribute('aria-selected', String(active));
      tab.tabIndex = active ? 0 : -1;
      document.getElementById(tab.getAttribute('aria-controls')).hidden = !active;
    });
    scheduleNavigation();
  }
  tabs.forEach((tab, index) => {
    tab.addEventListener('click', () => activateTab(tab));
    tab.addEventListener('keydown', event => {
      const indices = { ArrowRight: (index + 1) % tabs.length, ArrowLeft: (index + tabs.length - 1) % tabs.length, Home: 0, End: tabs.length - 1 };
      if (!(event.key in indices)) return;
      event.preventDefault();
      const next = tabs[indices[event.key]];
      activateTab(next);
      next.focus();
    });
  });

  const dialog = document.querySelector('#detail-dialog');
  const dialogContent = document.querySelector('#dialog-content');
  let opener;
  function openDialog(button, ...content) {
    opener = button;
    dialogContent.replaceChildren(...content);
    dialog.showModal();
  }
  document.querySelector('#experience').addEventListener('click', event => {
    const link = event.target.closest('.certificate-preview');
    if (!link || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    openDialog(link, link.closest('.certificate').querySelector('template').content.cloneNode(true));
  });
  dialog.addEventListener('close', () => {
    dialogContent.replaceChildren();
    opener?.focus({ preventScroll: true });
  });

  const form = document.querySelector('.contact-form');
  if (form) {
    const status = form.querySelector('.form-status');
    const send = form.querySelector('button[type=submit]');
    form.addEventListener('submit', async event => {
      event.preventDefault();
      send.disabled = true; send.textContent = 'Sending…';
      status.className = 'form-status'; status.textContent = '';
      try {
        const response = await fetch(form.action, { method: 'POST', body: new FormData(form), headers: { Accept: 'application/json' } });
        const result = await response.json();
        if (!response.ok || !result.success) throw new Error(result.message || 'Failed');
        form.reset();
        status.className = 'form-status ok'; status.textContent = 'Sent. Thanks, I’ll reply by email.';
      } catch {
        status.className = 'form-status err'; status.textContent = 'Could not send. Please email me directly.';
      } finally {
        send.disabled = false; send.textContent = 'Send message';
      }
    });
  }
})();
