{
  const $ = s => document.querySelector(s);
  const ETSY = 'https://www.etsy.com/shop/ClarkCustomMade';
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* Weather faces: real firmware renders */
  const faces = [
    ['nice', 'Nice day', 'Gorgeous day. Go.'],
    ['hot', 'Hot', 'Hot one. Bring water.'],
    ['rain', 'Rain', "Umbrella out. Don't forget yours."],
    ['snow', 'Snow', 'Beanie on. Dress warm, it\'s snowing.'],
    ['cold', 'Cold', 'Brr. Grab a warm jacket.'],
    ['storm', 'Storm', 'Severe storm warning, right on the screen.'],
    ['day', 'Everyday', 'Time, weather, high and low, sunrise and sunset.'],
    ['night', 'Night', 'Dim red after bedtime. Sweet dreams.']
  ];
  const chips = $('#chips'), scr = $('#scr'), say = $('#say');
  chips.innerHTML = faces.map((f, i) => `<button role="tab" id="face-${f[0]}" aria-selected="${i === 0}">${f[1]}</button>`).join('');
  faces.forEach(f => { const im = new Image(); im.src = `assets/img/screens/${f[0]}.webp`; });
  let cur = 0, timer = null;
  const show = i => {
    cur = i;
    const f = faces[i];
    chips.querySelectorAll('button').forEach((b, j) => b.setAttribute('aria-selected', j === i));
    scr.classList.add('fade');
    setTimeout(() => { scr.src = `assets/img/screens/${f[0]}.webp`; scr.alt = `Clock screen: ${f[2]}`; scr.classList.remove('fade'); }, reduce ? 0 : 200);
    say.textContent = f[2];
  };
  chips.addEventListener('click', e => {
    const b = e.target.closest('button'); if (!b) return;
    clearInterval(timer); timer = null;
    show([...chips.children].indexOf(b));
  });
  show(0);
  if (!reduce) {
    const io = new IntersectionObserver(es => es.forEach(en => {
      if (en.isIntersecting && timer === null && !chips.dataset.touched) timer = setInterval(() => show((cur + 1) % faces.length), 3200);
      if (!en.isIntersecting && timer) { clearInterval(timer); timer = null; }
    }), { threshold: .4 });
    io.observe($('#faces'));
    chips.addEventListener('click', () => { chips.dataset.touched = 1; });
  }

  /* Pals */
  const pals = [
    ['juno', 'Juno', 'The tall one, with antennae and a friendly wave.', '2.8 × 4.5 × 1.6 in'],
    ['scout', 'Scout', 'Stands on its own two feet, wind‑up key on top.', '2.7 × 3.4 × 1.6 in'],
    ['tilly', 'Tilly', 'A ball‑joint neck that tilts, turns and nods.', '2.8 × 4.3 × 1.7 in'],
    ['perch', 'Perch', 'A low desk stand that leans back for easy reading.', '2.6 × 2.9 × 1.7 in']
  ];
  $('#cards').innerHTML = pals.map(p => `<article class="card">
    <img src="assets/img/${p[0]}.webp" alt="${p[1]}, a savvi pal robot clock, on a desk" width="900" height="900" loading="lazy">
    <div><h3>${p[1]}</h3><p>${p[2]}</p><p class="size">${p[3]}</p><a href="${ETSY}" rel="noopener">Shop ${p[1]} on Etsy</a></div>
  </article>`).join('');

  /* Colors */
  const colors = [['red', '#D5262C'], ['yellow', '#E9C83A'], ['white', '#ECECE8'], ['green', '#1E9C5C'], ['black', '#25252B'], ['orange', '#EE6B1E']];
  let robot = 'juno', color = 'orange';
  const pickers = pals.concat([['box', 'Box']]);
  $('#robots').innerHTML = pickers.map(p => `<button role="tab" id="r-${p[0]}" aria-selected="${p[0] === robot}">${p[1]}</button>`).join('');
  $('#swatches').innerHTML = colors.map(c => `<button role="radio" id="c-${c[0]}" aria-label="${c[0]}" aria-checked="${c[0] === color}" style="--c:${c[1]}"></button>`).join('');
  const img = $('#colorimg');
  const paint = () => {
    const name = pickers.find(p => p[0] === robot)[1];
    $('#pickname').nextElementSibling.href = robot === 'box' ? 'https://www.etsy.com/listing/4635210936' : ETSY;
    img.style.opacity = .4;
    const n = new Image();
    n.onload = () => { img.src = n.src; img.alt = `${name} in ${color}`; img.style.opacity = 1; };
    n.src = `assets/img/colors/${robot}-${color}.webp`;
    $('#pickname').textContent = `${name} in ${color}`;
    document.querySelectorAll('#robots button').forEach(b => b.setAttribute('aria-selected', b.id === 'r-' + robot));
    document.querySelectorAll('#swatches button').forEach(b => b.setAttribute('aria-checked', b.id === 'c-' + color));
  };
  $('#robots').addEventListener('click', e => { const b = e.target.closest('button'); if (b) { robot = b.id.slice(2); paint(); } });
  $('#swatches').addEventListener('click', e => { const b = e.target.closest('button'); if (b) { color = b.id.slice(2); paint(); } });

  /* Day / night slider */
  const cmp = $('#compare'), slide = $('#slide');
  const setX = () => cmp.style.setProperty('--x', slide.value + '%');
  slide.addEventListener('input', setX); setX();

  /* Exploded video: play only while visible */
  const vid = document.querySelector('.phone video');
  if (reduce) { vid.removeAttribute('autoplay'); vid.pause(); vid.controls = true; }
  else {
    const vo = new IntersectionObserver(es => es.forEach(en => en.isIntersecting ? vid.play().catch(() => {}) : vid.pause()), { threshold: .25 });
    vo.observe(vid);
  }

  /* Size blueprints in the FAQ */
  const sizes = { juno: [71, 115, 41], scout: [67, 86, 41], tilly: [70, 110, 43], perch: [66, 73, 43] };
  const inch = { juno: '2.8 × 4.5 × 1.6', scout: '2.7 × 3.4 × 1.6', tilly: '2.8 × 4.3 × 1.7', perch: '2.6 × 2.9 × 1.7' };
  const st = $('#sizetabs'), si = $('#sizeimg');
  st.innerHTML = pals.map(p => `<button role="tab" id="s-${p[0]}" aria-selected="${p[0] === 'juno'}">${p[1]}</button>`).join('');
  st.addEventListener('click', e => {
    const b = e.target.closest('button'); if (!b) return;
    const r = b.id.slice(2), name = pals.find(p => p[0] === r)[1], d = sizes[r], ins = inch[r].split(' × ');
    st.querySelectorAll('button').forEach(x => x.setAttribute('aria-selected', x === b));
    si.src = `assets/img/size-${r}.webp`;
    si.alt = `${name} blueprint: ${d[0]} mm (${ins[0]} in) wide, ${d[1]} mm (${ins[1]} in) tall, ${d[2]} mm (${ins[2]} in) deep`;
    $('#sizecap').textContent = `${name}: ${d.join(' × ')} mm (${inch[r]} in)`;
  });
  for (const a of document.querySelectorAll('a[href="#size"]')) a.addEventListener('click', () => { $('#size').open = true; });
}
