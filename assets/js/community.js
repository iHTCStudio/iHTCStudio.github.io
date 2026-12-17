(function () {
  "use strict";

  var root = document.querySelector("[data-community-page]");
  if (!root) return;

  function currentLang() {
    return document.documentElement.getAttribute("lang") || "en";
  }

  function localeList(el) {
    return (el.getAttribute("data-locales") || "").trim().split(/\s+/).filter(Boolean);
  }

  function filterCards() {
    var lang = currentLang();
    var anyWidget = false;
    root.querySelectorAll("[data-community-card]").forEach(function (card) {
      var show = localeList(card).indexOf(lang) !== -1;
      card.hidden = !show;
      if (show && card.closest("[data-community-grid='iwidget']")) {
        anyWidget = true;
      }
    });
    var widgetBlock = root.querySelector("[data-community-block='iwidget']");
    if (widgetBlock) {
      widgetBlock.hidden = !anyWidget;
    }
  }

  function copyText(text) {
    if (!text) return Promise.reject();
    if (navigator.clipboard && navigator.clipboard.writeText) {
      return navigator.clipboard.writeText(text);
    }
    return new Promise(function (resolve, reject) {
      try {
        var ta = document.createElement("textarea");
        ta.value = text;
        ta.setAttribute("readonly", "");
        ta.style.position = "fixed";
        ta.style.left = "-9999px";
        document.body.appendChild(ta);
        ta.select();
        var ok = document.execCommand("copy");
        document.body.removeChild(ta);
        ok ? resolve() : reject();
      } catch (e) {
        reject(e);
      }
    });
  }

  function copiedLabel(btn) {
    var lang = currentLang();
    var labels = document.querySelector("[data-community-copied-labels]");
    var msg = "Copied";
    if (labels) {
      var pick = labels.querySelector('[lang="' + lang + '"]') || labels.querySelector('[lang="en"]');
      if (pick) msg = pick.textContent;
    }
    var toast = document.querySelector("[data-community-toast]");
    if (toast) {
      toast.textContent = msg;
      setTimeout(function () { toast.textContent = ""; }, 2000);
    }
    var spans = btn.querySelectorAll("[lang]");
    spans.forEach(function (s) {
      if (s.getAttribute("lang") === lang) {
        var prev = s.textContent;
        s.textContent = msg;
        setTimeout(function () { s.textContent = prev; }, 2000);
      }
    });
  }

  var modal = document.querySelector("[data-community-modal]");
  var modalImg = modal && modal.querySelector("[data-community-modal-img]");

  function openModal(src, title) {
    if (!modal || !modalImg) return;
    modalImg.src = src;
    modalImg.alt = title || "";
    modal.hidden = false;
    modal.setAttribute("aria-hidden", "false");
    document.body.classList.add("community-modal-open");
    var dialog = modal.querySelector(".community-modal__dialog");
    if (dialog) dialog.focus();
  }

  function closeModal() {
    if (!modal) return;
    modal.hidden = true;
    modal.setAttribute("aria-hidden", "true");
    document.body.classList.remove("community-modal-open");
    if (modalImg) {
      modalImg.src = "";
      modalImg.alt = "";
    }
  }

  root.querySelectorAll("[data-community-qr]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      openModal(btn.getAttribute("data-qr-src"), btn.getAttribute("data-qr-title"));
    });
  });

  root.querySelectorAll("[data-community-copy]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var val = btn.getAttribute("data-copy-value");
      copyText(val).then(function () {
        copiedLabel(btn);
      }).catch(function () {
        window.prompt(btn.getAttribute("data-copy-fallback") || "Copy:", val);
      });
    });
  });

  if (modal) {
    modal.querySelectorAll("[data-community-modal-dismiss]").forEach(function (el) {
      el.addEventListener("click", closeModal);
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && !modal.hidden) closeModal();
    });
  }

  filterCards();
  var langObserver = new MutationObserver(filterCards);
  langObserver.observe(document.documentElement, { attributes: true, attributeFilter: ["lang"] });
})();