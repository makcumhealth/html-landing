/* ===========================================================
   ОБЩИЙ СКРИПТ САЙТА
   Калькулятор · меню · FAQ · загрузка файлов · попапы · форма
   =========================================================== */
(function () {
  var el = function (id) { return document.getElementById(id); };

  /* =========================================================
     1. КАЛЬКУЛЯТОР
     Формула:
       цена за страницу = базовая цена уровня
                        × коэффициент вида работы
                        × коэффициент фахрихтунга
                        × коэффициент срочности (по дате сдачи)
       итог             = цена за страницу × число страниц
                        − 7 % при указанном телефоне
                        − скидка по промокоду
     ========================================================= */

  // Промокоды: код -> процент скидки. Добавляйте свои.
  var PROMOS = { 'START10': 10, 'UNI5': 5 };

  function fristKoeffizient(datumString) {
    if (!datumString) return { k: 1.00, text: 'Ohne Termin — Standardfrist' };
    var ziel = new Date(datumString);
    var heute = new Date();
    heute.setHours(0, 0, 0, 0);
    var tage = Math.ceil((ziel - heute) / 86400000);

    if (isNaN(tage)) return { k: 1.00, text: '' };
    if (tage < 0)    return { k: 1.35, text: 'Termin liegt in der Vergangenheit' };
    if (tage < 7)    return { k: 1.35, text: tage + ' Tage — Eilzuschlag 35 %' };
    if (tage < 14)   return { k: 1.20, text: tage + ' Tage — Zuschlag 20 %' };
    if (tage <= 30)  return { k: 1.10, text: tage + ' Tage — Zuschlag 10 %' };
    return { k: 1.00, text: tage + ' Tage — kein Zuschlag' };
  }

  if (el('artTyp')) {
    var felder = ['artTyp', 'niveau', 'seiten', 'fach', 'liefertermin', 'telefon', 'promo'];

    var berechnen = function () {
      var basis  = parseFloat(el('niveau').value);
      var typ    = parseFloat(el('artTyp').value);
      var fach   = parseFloat(el('fach').value);
      var seiten = Math.max(1, parseInt(el('seiten').value, 10) || 1);

      var frist = fristKoeffizient(el('liefertermin') ? el('liefertermin').value : '');
      if (el('fristHint')) el('fristHint').textContent = frist.text;

      var proSeite = basis * typ * fach * frist.k;
      var gesamt   = proSeite * seiten;

      // скидка 7 % за телефон
      var rabatte = [];
      var telefon = el('telefon') ? el('telefon').value.replace(/\D/g, '') : '';
      if (telefon.length >= 6) {
        gesamt *= 0.93;
        rabatte.push('7 % Telefonrabatt');
      }

      // промокод
      var code = el('promo') ? el('promo').value.trim().toUpperCase() : '';
      if (PROMOS[code]) {
        gesamt *= (1 - PROMOS[code] / 100);
        rabatte.push(PROMOS[code] + ' % Promocode ' + code);
        if (el('promoHint')) el('promoHint').textContent = 'Code aktiviert: −' + PROMOS[code] + ' %';
      } else if (el('promoHint')) {
        el('promoHint').textContent = code ? 'Code unbekannt' : '';
      }

      // блоки цены показываются только там, где они есть в разметке
      if (el('gesamt')) {
        el('gesamt').textContent = Math.round(gesamt).toLocaleString('de-DE') + ' €';
      }
      if (el('proSeite')) {
        el('proSeite').textContent =
          (gesamt / seiten).toLocaleString('de-DE', { minimumFractionDigits: 2, maximumFractionDigits: 2 }) +
          ' € pro Seite · ' + seiten + ' Seiten';
      }

      if (el('rabattZeile')) {
        el('rabattZeile').textContent = rabatte.length ? 'inkl. ' + rabatte.join(' + ') : '';
      }
    };

    felder.forEach(function (id) {
      var node = el(id);
      if (!node) return;
      node.addEventListener('input', berechnen);
      node.addEventListener('change', berechnen);
    });

    // дата сдачи по умолчанию: сегодня + 30 дней
    if (el('liefertermin') && !el('liefertermin').value) {
      var d = new Date();
      d.setDate(d.getDate() + 30);
      el('liefertermin').value = d.toISOString().slice(0, 10);
    }
    berechnen();

    // перенос данных калькулятора в форму заказа
    var cta = el('calcCta');
    if (cta) {
      cta.addEventListener('click', function () {
        var map = [['artTyp', 'f-typ'], ['fach', 'f-fach'], ['seiten', 'f-seiten'],
                   ['liefertermin', 'f-frist'], ['telefon', 'f-tel'], ['promo', 'f-promo'],
                   ['vorwahl', 'f-vorwahl']];
        map.forEach(function (pair) {
          var from = el(pair[0]), to = el(pair[1]);
          if (from && to) to.value = from.value;
        });
        var niveau = el('niveau'), fNiveau = el('f-niveau');
        if (niveau && fNiveau) {
          fNiveau.value = niveau.selectedOptions[0].textContent.split('—')[0].trim();
        }
      });
    }
  }

  /* =========================================================
     2. МЕНЮ: бургер и выпадающие подменю
     ========================================================= */
  var burger = el('burger');
  if (burger) {
    burger.addEventListener('click', function () {
      var nav = el('navLinks');
      var offen = nav.classList.toggle('open');
      burger.setAttribute('aria-expanded', offen ? 'true' : 'false');
      burger.setAttribute('aria-label', offen ? 'Menü schließen' : 'Menü öffnen');
      document.body.classList.toggle('menue-offen', offen);
      if (offen) {
        // панель начинается ровно под шапкой — чтобы крестик оставался видимым
        var reihe = document.querySelector('header .container.nav');
        if (reihe) {
          document.documentElement.style.setProperty(
            '--menue-top', Math.round(reihe.getBoundingClientRect().bottom) + 'px');
        }
      }
    });
    // закрыть по Esc
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && el('navLinks').classList.contains('open')) burger.click();
    });
  }

  function menueSchliessen() {
    var nav = el('navLinks');
    if (nav && nav.classList.contains('open')) {
      nav.classList.remove('open');
      document.body.classList.remove('menue-offen');
      if (burger) {
        burger.setAttribute('aria-expanded', 'false');
        burger.setAttribute('aria-label', 'Menü öffnen');
      }
    }
  }

  // На мобильных подменю раскрывается по тапу, на десктопе — по наведению (CSS)
  document.querySelectorAll('.has-drop > a').forEach(function (a) {
    a.addEventListener('click', function (e) {
      if (window.innerWidth <= 980) {
        e.preventDefault();
        a.parentElement.classList.toggle('open');
      }
    });
  });

  window.addEventListener('resize', function () {
    if (window.innerWidth > 980) menueSchliessen();
  });

  document.querySelectorAll('#navLinks a').forEach(function (a) {
    a.addEventListener('click', function () {
      if (!a.parentElement.classList.contains('has-drop')) menueSchliessen();
    });
  });

  /* =========================================================
     3. FAQ-аккордеон
     ========================================================= */
  document.querySelectorAll('.faq-q').forEach(function (q) {
    q.addEventListener('click', function () {
      var item = q.parentElement;
      var answer = item.querySelector('.faq-a');
      var isOpen = item.classList.contains('open');
      document.querySelectorAll('.faq-item').forEach(function (i) {
        i.classList.remove('open');
        i.querySelector('.faq-a').style.maxHeight = null;
      });
      if (!isOpen) {
        item.classList.add('open');
        answer.style.maxHeight = answer.scrollHeight + 'px';
      }
    });
  });

  /* =========================================================
     4. ЗАГРУЗКА ФАЙЛОВ (drag & drop)
     ========================================================= */
  var dz = el('dropzone'), fileInput = el('f-datei'), fileList = el('filelist');
  if (dz && fileInput) {
    var zeigeDateien = function () {
      fileList.innerHTML = '';
      Array.prototype.forEach.call(fileInput.files, function (f) {
        var row = document.createElement('div');
        row.textContent = '📎 ' + f.name + ' (' + Math.round(f.size / 1024) + ' KB)';
        fileList.appendChild(row);
      });
    };

    dz.addEventListener('click', function () { fileInput.click(); });
    fileInput.addEventListener('change', zeigeDateien);

    ['dragenter', 'dragover'].forEach(function (ev) {
      dz.addEventListener(ev, function (e) { e.preventDefault(); dz.classList.add('drag'); });
    });
    ['dragleave', 'drop'].forEach(function (ev) {
      dz.addEventListener(ev, function (e) { e.preventDefault(); dz.classList.remove('drag'); });
    });
    dz.addEventListener('drop', function (e) {
      fileInput.files = e.dataTransfer.files;
      zeigeDateien();
    });
  }

  /* =========================================================
     5. ПОПАПЫ
     — скидка: через 25 секунд, один раз за сессию
     — exit-intent: при движении курсора к закрытию вкладки
     — подтверждение промокода: после отправки формы
     ========================================================= */
  var oeffne = function (id) {
    var m = el(id);
    if (m) m.classList.add('show');
  };
  var schliesse = function (m) { m.classList.remove('show'); };

  document.querySelectorAll('.modal').forEach(function (m) {
    m.addEventListener('click', function (e) {
      if (e.target === m || e.target.hasAttribute('data-close')) schliesse(m);
    });
  });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') document.querySelectorAll('.modal.show').forEach(schliesse);
  });

  // sessionStorage может быть недоступен — оборачиваем в try
  var gesehen = function (key) {
    try { return sessionStorage.getItem(key) === '1'; } catch (e) { return false; }
  };
  var merke = function (key) {
    try { sessionStorage.setItem(key, '1'); } catch (e) {}
  };

  if (el('modalPromo') && !gesehen('promoGesehen')) {
    setTimeout(function () {
      if (!document.querySelector('.modal.show')) {
        oeffne('modalPromo');
        merke('promoGesehen');
      }
    }, 25000);
  }

  /* =========================================================
     6. ГОД В ПОДВАЛЕ
     ========================================================= */
  var jahr = el('jahr');
  if (jahr) jahr.textContent = new Date().getFullYear();

})();


/* ===========================================================
   ОТПРАВКА ФОРМ ЧЕРЕЗ FORMSPREE
   Работает для анкеты в первом экране (#anfrageForm)
   и для большой формы внизу страницы (#orderForm).

   >>> ЧТОБЫ ВКЛЮЧИТЬ: зарегистрируйтесь на formspree.io, создайте форму,
       скопируйте её endpoint (вида https://formspree.io/f/abcdwxyz)
       и вставьте в CFG["formspree"] в build.py, затем python3 build.py
   =========================================================== */
(function () {
  var TEXT_OK    = 'Vielen Dank! Ihre Anfrage wurde erfolgreich übermittelt. ' +
                   'Wir melden uns schnellstmöglich bei Ihnen.';
  var TEXT_FEHLER = 'Die Anfrage konnte nicht gesendet werden. Bitte versuchen Sie es erneut.';
  var TEXT_SENDEN = 'Anfrage wird gesendet…';
  var GELADEN_UM  = Date.now();   // ловушка по времени: боты отправляют мгновенно

  var LABELS = {
    leistung: 'Leistung', fachrichtung: 'Fachrichtung', niveau: 'Qualitätslevel',
    seiten: 'Seitenzahl', liefertermin: 'Liefertermin', promocode: 'Promocode',
    telefon: 'Telefonnummer', thema: 'Thema der Arbeit', nickname: 'Nickname',
    email: 'E-Mail', arbeitstyp: 'Art der Arbeit', paket: 'Paket', preis: 'Berechneter Richtpreis',
    datenschutz_agb: 'Datenschutz & AGB akzeptiert', newsletter: 'Newsletter', formular: 'Formular'
  };

  function status(form, art, text) {
    var box = form.querySelector('.form-status');
    if (!box) return;
    box.className = 'form-status ' + art + ' sichtbar';
    box.textContent = text;
  }

  function sammeln(form) {
    var daten = {};
    var felder = form.querySelectorAll('input[name], select[name], textarea[name]');
    var vorwahl = '';
    Array.prototype.forEach.call(felder, function (f) {
      var n = f.getAttribute('name');
      if (n === '_gotcha') return;
      if (n === 'vorwahl') { vorwahl = f.value; return; }
      if (f.type === 'radio') {
        if (f.checked) daten[LABELS[n] || n] = f.value;
        return;
      }
      if (f.type === 'checkbox') {
        daten[LABELS[n] || n] = f.checked ? 'Ja' : 'Nein';
        return;
      }
      var wert = f.value;
      // у select с data-text отправляем читаемую подпись, а не служебный код
      if (f.tagName === 'SELECT' && f.hasAttribute('data-text') && f.selectedOptions[0]) {
        wert = f.selectedOptions[0].textContent.trim();
      }
      if (n === 'telefon' && wert) wert = (vorwahl ? vorwahl + ' ' : '') + wert;
      daten[LABELS[n] || n] = wert || '—';
    });
    daten['Seite'] = location.href;
    daten['_subject'] = 'Neue Anfrage über die Website';
    return daten;
  }

  function absenden(form) {
    var ziel = form.getAttribute('action');
    var knopf = form.querySelector('button[type="submit"]');
    var beschriftung = knopf ? knopf.textContent : '';

    // 1. honeypot: поле скрыто от людей — если заполнено, это бот
    var hp = form.querySelector('input[name="_gotcha"]');
    if (hp && hp.value) return;

    // 2. ловушка по времени: человек не успевает заполнить форму за 3 секунды
    if (Date.now() - GELADEN_UM < 3000) {
      status(form, 'fehler', TEXT_FEHLER);
      return;
    }

    if (!ziel || ziel.indexOf('DEINE_FORM_ID') > -1) {
      status(form, 'fehler',
        'Formspree ist noch nicht eingerichtet: Endpoint in CFG["formspree"] eintragen.');
      return;
    }

    if (knopf) { knopf.disabled = true; knopf.textContent = TEXT_SENDEN; }
    var box = form.querySelector('.form-status');
    if (box) box.className = 'form-status';   // прячем прежнее сообщение об ошибке

    fetch(ziel, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' },
      body: JSON.stringify(sammeln(form))
    }).then(function (r) {
      if (!r.ok) throw new Error('HTTP ' + r.status);
      form.querySelectorAll('.calc-form, .form-3, .form-abschluss, .calc-result')
          .forEach(function (n) { n.style.display = 'none'; });
      var ok = form.querySelector('.form-status');
      if (ok) form.appendChild(ok);
      status(form, 'ok', TEXT_OK);
      form.reset();
    }).catch(function () {
      status(form, 'fehler', TEXT_FEHLER);
      if (knopf) { knopf.disabled = false; knopf.textContent = beschriftung; }
    });
  }

  /* ---------------------------------------------------------
     СВЯЗЬ ДВУХ ФОРМ
     Что человек ввёл в анкете первого экрана, подставляется
     в большую форму внизу — чтобы не заполнять всё заново.
     Поле, которое пользователь тронул сам, больше не перезаписывается.
     Формы при этом остаются независимыми: отправляется только та,
     на которой нажали кнопку.
     --------------------------------------------------------- */
  function verbinden() {
    var oben  = document.getElementById('anfrageForm');
    var unten = document.getElementById('orderForm');
    if (!oben || !unten) return;

    // [что вверху, что внизу, копировать по номеру пункта в списке]
    var paare = [
      ['artTyp', 'f-typ', true], ['fach', 'f-fach', true],
      ['seiten', 'f-seiten', false], ['liefertermin', 'f-frist', false],
      ['promo', 'f-promo', false], ['telefon', 'f-tel', false],
      ['vorwahl', 'f-vorwahl', true]
    ];

    // помечаем поля, которые пользователь заполнил вручную внизу
    paare.concat([['', 'f-niveau', false]]).forEach(function (p) {
      var ziel = document.getElementById(p[1]);
      if (ziel) ziel.addEventListener('input', function () { ziel.dataset.selbst = '1'; });
      if (ziel) ziel.addEventListener('change', function () { ziel.dataset.selbst = '1'; });
    });

    function uebertragen() {
      paare.forEach(function (p) {
        var von = document.getElementById(p[0]), zu = document.getElementById(p[1]);
        if (!von || !zu || zu.dataset.selbst) return;
        if (p[2] && von.tagName === 'SELECT' && zu.tagName === 'SELECT'
            && von.options.length === zu.options.length) {
          zu.selectedIndex = von.selectedIndex;   // списки одинаковые — копируем по позиции
        } else {
          zu.value = von.value;
        }
      });
      // уровень качества: внизу другой список, ищем по первому слову
      var niveau = document.getElementById('niveau'), fNiveau = document.getElementById('f-niveau');
      if (niveau && fNiveau && !fNiveau.dataset.selbst && niveau.selectedOptions[0]) {
        var stufe = niveau.selectedOptions[0].textContent.split('—')[0].trim();
        Array.prototype.forEach.call(fNiveau.options, function (o, i) {
          if (o.textContent.trim() === stufe) fNiveau.selectedIndex = i;
        });
      }
    }

    oben.addEventListener('change', uebertragen);
    oben.addEventListener('input', uebertragen);
    uebertragen();
  }
  verbinden();

  ['anfrageForm', 'orderForm', 'kostenrechnerForm'].forEach(function (id) {
    var form = document.getElementById(id);
    if (!form) return;
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!form.checkValidity()) { form.reportValidity(); return; }
      absenden(form);
    });
  });
})();

/* ===========================================================
   ВИДЕО И ВИДЖЕТ НАГРАД
   =========================================================== */
(function () {
  /* --- Видео: YouTube подгружается только после клика (DSGVO) --- */
  var facade = document.getElementById('videoFacade');
  if (facade) {
    var starten = function () {
      var id = facade.getAttribute('data-yt');
      if (!id || id === 'VIDEO_ID') {
        facade.querySelector('.video-hinweis').textContent =
          'Video-ID fehlt — tragen Sie sie im Attribut data-yt ein (build.py, video_block()).';
        return;
      }
      var frame = document.createElement('iframe');
      frame.className = 'video-frame';
      frame.src = 'https://www.youtube-nocookie.com/embed/' + id + '?autoplay=1&rel=0';
      frame.allow = 'accelerometer; autoplay; encrypted-media; picture-in-picture';
      frame.allowFullscreen = true;
      frame.title = 'Video';
      facade.parentNode.replaceChild(frame, facade);
    };
    facade.addEventListener('click', starten);
    facade.addEventListener('keydown', function (e) {
      if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); starten(); }
    });
  }

  /* --- Закрытие плавающего виджета наград --- */
  var peClose = document.getElementById('peClose');
  if (peClose) {
    peClose.addEventListener('click', function () {
      document.getElementById('peWidget').style.display = 'none';
      try { sessionStorage.setItem('peZu', '1'); } catch (e) {}
    });
    try {
      if (sessionStorage.getItem('peZu') === '1') {
        document.getElementById('peWidget').style.display = 'none';
      }
    } catch (e) {}
  }
})();

/* ===========================================================
   ПОЯВЛЕНИЕ БЛОКОВ ПРИ ПРОКРУТКЕ
   Отключается системной настройкой «уменьшить движение».
   =========================================================== */
(function () {
  var reduziert = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (reduziert || !('IntersectionObserver' in window)) return;

  var ziele = document.querySelectorAll(
    'section > .container > .center, .cards > *, .fachgrid > *, .plans > *, ' +
    '.tools > *, .paygrid > *, .steps-num > *, .video-grid > *, .ds-grid > *, .siegel > *'
  );
  ziele.forEach(function (n, i) {
    n.classList.add('reveal');
    n.style.transitionDelay = (Math.min(i % 6, 5) * 60) + 'ms';
  });

  var beobachter = new IntersectionObserver(function (eintraege) {
    eintraege.forEach(function (e) {
      if (e.isIntersecting) {
        e.target.classList.add('sichtbar');
        beobachter.unobserve(e.target);
      }
    });
  }, { rootMargin: '0px 0px -12% 0px', threshold: 0.08 });

  ziele.forEach(function (n) { beobachter.observe(n); });

  // Страховка: если что-то пойдёт не так, через 3 секунды показываем всё
  setTimeout(function () {
    document.querySelectorAll('.reveal:not(.sichtbar)').forEach(function (n) {
      n.classList.add('sichtbar');
    });
  }, 3000);
})();


/* ===========================================================
   БОЛЬШОЙ КАЛЬКУЛЯТОР СТОИМОСТИ (страница цен)

   Формула:
     цена за страницу = база пакета
                      × коэффициент вида работы
                      × коэффициент фахрихтунга
                      × коэффициент срочности (считается от даты сдачи)
     итог             = цена за страницу × число страниц
     Richtpreis       = итог −10 % … итог +10 %

   При итоге выше 1.500 € показываем оплату в три этапа.
   =========================================================== */
(function () {
  var form = document.getElementById('kostenrechnerForm');
  if (!form) return;

  var GRENZE_RATEN = 1500;   // с какой суммы предлагаем оплату в Raten

  var q = function (id) { return document.getElementById(id); };
  var typ = q('kr-typ'), fach = q('kr-fach'), frist = q('kr-frist'),
      seiten = q('kr-seiten'), slider = q('kr-slider');

  function eur(n) {
    return Math.round(n).toLocaleString('de-DE') + ' €';
  }
  function auf10(n) { return Math.round(n / 10) * 10; }

  function frist_koef() {
    if (!frist.value) return { k: 1, text: '' };
    var tage = Math.ceil((new Date(frist.value) - new Date()) / 86400000);
    if (tage < 0)   return { k: 1.35, text: 'Termin liegt in der Vergangenheit' };
    if (tage < 7)   return { k: 1.35, text: tage + ' Tage — Eilzuschlag 35 %' };
    if (tage < 14)  return { k: 1.20, text: tage + ' Tage — Zuschlag 20 %' };
    if (tage <= 30) return { k: 1.10, text: tage + ' Tage — Zuschlag 10 %' };
    return { k: 1.00, text: tage + ' Tage — kein Zuschlag' };
  }

  function paket() {
    var r = form.querySelector('input[name="paket"]:checked');
    return { name: r ? r.value : 'Standard', basis: r ? parseFloat(r.dataset.preis) : 35 };
  }

  function rechnen() {
    var p = paket();
    var f = frist_koef();
    var anzahl = Math.max(1, parseInt(seiten.value, 10) || 1);
    var proSeite = p.basis
                 * parseFloat(typ.value || 1)
                 * parseFloat(fach.value || 1)
                 * f.k;
    var gesamt = proSeite * anzahl;
    var von = auf10(gesamt * 0.9), bis = auf10(gesamt * 1.1);

    q('kr-preis').textContent = 'ca. ' + von.toLocaleString('de-DE') + ' – ' + eur(bis);
    q('kr-fristHint').textContent = f.text;
    q('kr-summe').textContent =
      typ.selectedOptions[0].textContent + ' · ' + fach.selectedOptions[0].textContent +
      ' · ' + anzahl + ' Seiten · ' + p.name + ' · ab ' + Math.round(proSeite) + ' € pro Seite';

    // оплата в рассрочку при крупной сумме
    var raten = q('kr-raten');
    if (gesamt > GRENZE_RATEN) {
      raten.hidden = false;
      raten.innerHTML = '<b>Zahlung in Raten möglich:</b> z. B. 3 Etappen à ca. ' +
        eur(gesamt / 3) + ' — jede Rate erst nach Erhalt des jeweiligen Teils.';
    } else {
      raten.hidden = true;
    }

    q('kr-preisFeld').value = 'ca. ' + von + ' – ' + bis + ' € (' + Math.round(proSeite) +
                              ' € pro Seite, ' + anzahl + ' Seiten, Paket ' + p.name + ')';
  }

  // срок по умолчанию: через 30 дней
  if (!frist.value) {
    var d = new Date(); d.setDate(d.getDate() + 30);
    frist.value = d.toISOString().slice(0, 10);
  }

  // ползунок и поле «страницы» держим синхронно
  slider.addEventListener('input', function () { seiten.value = slider.value; rechnen(); });
  seiten.addEventListener('input', function () {
    var v = parseInt(seiten.value, 10) || 1;
    slider.value = Math.min(v, parseInt(slider.max, 10));
    rechnen();
  });
  form.addEventListener('change', rechnen);
  slider.value = seiten.value;
  rechnen();

  /* --- подсказки «i»: на телефоне открываются по нажатию --- */
  form.querySelectorAll('.kr-info').forEach(function (i) {
    i.addEventListener('click', function (e) {
      e.preventDefault(); e.stopPropagation();
      var war = i.classList.contains('offen');
      form.querySelectorAll('.kr-info').forEach(function (x) { x.classList.remove('offen'); });
      if (!war) i.classList.add('offen');
    });
  });
  document.addEventListener('click', function () {
    form.querySelectorAll('.kr-info.offen').forEach(function (x) { x.classList.remove('offen'); });
  });

  /* --- клик по «Jetzt Preis kalkulieren» на этой же странице:
         не перезагружаем её, а плавно подкручиваем к калькулятору --- */
  var ziel = document.getElementById('kostenrechner');
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href*="#kostenrechner"]');
    if (!a || !ziel) return;
    e.preventDefault();
    ziel.scrollIntoView({ behavior: 'smooth', block: 'start' });
    history.replaceState(null, '', '#kostenrechner');
    ziel.classList.add('kr-hebt-hervor');
    setTimeout(function () { ziel.classList.remove('kr-hebt-hervor'); }, 1400);
  });

  /* --- проверка: нужен телефон ИЛИ e-mail --- */
  var tel = q('kr-tel'), mail = q('kr-mail');
  function kontaktPruefen() {
    var ok = tel.value.trim() || mail.value.trim();
    tel.setCustomValidity(ok ? '' : 'Bitte Telefonnummer oder E-Mail angeben');
    mail.setCustomValidity(ok ? '' : 'Bitte Telefonnummer oder E-Mail angeben');
    return ok;
  }
  tel.addEventListener('input', kontaktPruefen);
  mail.addEventListener('input', kontaktPruefen);
  form.addEventListener('submit', function () { kontaktPruefen(); }, true);
  kontaktPruefen();
})();
