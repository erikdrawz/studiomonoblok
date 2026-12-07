// Screenshot gallery for the game pages.
// Clicking a thumbnail shows that screenshot; otherwise it advances every 3 seconds.
// Auto-advance pauses while the pointer or keyboard focus is in the gallery,
// while the tab is hidden, and is off for visitors who prefer reduced motion.
(function () {
    const INTERVAL_MS = 3000;

    const gallery = document.querySelector('[data-gallery]');
    if (!gallery) return;

    const layers = gallery.querySelectorAll('.gallery-main img');
    const strip = gallery.querySelector('.gallery-thumbs');
    const thumbs = Array.from(gallery.querySelectorAll('.gallery-thumb'));
    const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

    let current = 0;   // index of the screenshot on screen
    let front = 0;     // which of the two image layers is visible
    let request = 0;   // guards against out-of-order loads on fast clicking
    let timer = null;
    let paused = false;

    function markActive(index) {
        thumbs.forEach((t, i) => {
            const active = i === index;
            t.classList.toggle('is-active', active);
            if (active) t.setAttribute('aria-current', 'true');
            else t.removeAttribute('aria-current');
        });
        // Keep the active thumbnail in view inside the strip (without scrolling the page)
        const t = thumbs[index];
        strip.scrollTo({
            left: t.offsetLeft - (strip.clientWidth - t.offsetWidth) / 2,
            behavior: reduceMotion ? 'auto' : 'smooth'
        });
    }

    function show(index) {
        index = (index + thumbs.length) % thumbs.length;
        if (index === current) return;
        current = index;
        markActive(index);

        const thumb = thumbs[index];
        const back = layers[1 - front];
        const token = ++request;
        back.src = thumb.dataset.full;
        back.alt = thumb.dataset.alt;

        const swap = () => {
            if (token !== request) return; // a newer request superseded this one
            back.classList.add('is-visible');
            back.removeAttribute('aria-hidden');
            layers[front].classList.remove('is-visible');
            layers[front].setAttribute('aria-hidden', 'true');
            front = 1 - front;
            preload(index + 1);
        };
        // If the image fails to load, keep showing the current screenshot
        back.decode().then(swap, () => { if (back.naturalWidth) swap(); });
    }

    function preload(index) {
        const t = thumbs[(index + thumbs.length) % thumbs.length];
        new Image().src = t.dataset.full;
    }

    function start() {
        if (reduceMotion || thumbs.length < 2) return;
        clearInterval(timer);
        timer = setInterval(() => {
            if (!paused && !document.hidden) show(current + 1);
        }, INTERVAL_MS);
    }

    thumbs.forEach((thumb, i) => {
        thumb.addEventListener('click', () => {
            show(i);
            start(); // restart the 3 s countdown after a manual pick
        });
    });

    gallery.addEventListener('mouseenter', () => { paused = true; });
    gallery.addEventListener('mouseleave', () => { paused = false; });
    gallery.addEventListener('focusin', () => { paused = true; });
    gallery.addEventListener('focusout', (e) => {
        if (!gallery.contains(e.relatedTarget)) paused = false;
    });

    preload(1);
    start();
})();
