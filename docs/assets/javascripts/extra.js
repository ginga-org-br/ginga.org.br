(function () {
  function getCurrentLang() {
    var path = (window.location && window.location.pathname ? window.location.pathname : '').toLowerCase();
    if (path.includes('/en/') || path.endsWith('/en')) return 'en';
    if (path.includes('/es/') || path.endsWith('/es')) return 'es';
    if (path.includes('/pt/') || path.endsWith('/pt')) return 'pt';
    var docLang = (typeof document !== 'undefined' && document.documentElement && document.documentElement.lang ? document.documentElement.lang : '').toLowerCase();
    if (docLang.startsWith('en')) return 'en';
    if (docLang.startsWith('es')) return 'es';
    if (docLang.startsWith('pt')) return 'pt';
    return 'pt';
  }

  function matchesLang(item, lang) {
    if (!item) return false;
    var loc = (item.location || '').toLowerCase();
    if (loc.includes('/' + lang + '/') || loc.startsWith(lang + '/')) return true;
    if (Array.isArray(item.path) && item.path.length > 0) {
      var root = item.path[0].toLowerCase();
      if (lang === 'pt' && root.includes('portugu')) return true;
      if (lang === 'en' && root.includes('english')) return true;
      if (lang === 'es' && root.includes('español')) return true;
    }
    return false;
  }

  function escapeTag(str) {
    if (typeof str !== 'string') return str;
    if (str.startsWith('<') && str.endsWith('>')) {
      return '&lt;' + str.slice(1, -1) + '&gt;';
    }
    return str;
  }

  function processSearchItem(item) {
    if (!item) return item;
    if (item.title) {
      item.title = escapeTag(item.title);
    }
    if (Array.isArray(item.path)) {
      item.path = item.path.map(escapeTag);
    }
    return item;
  }

  function parsePlaygroundConfig(raw) {
    if (!raw || typeof raw !== 'string') return null;
    try {
      var direct = JSON.parse(raw);
      return direct && typeof direct === 'object' && !Array.isArray(direct) ? direct : null;
    } catch (e) {}
    try {
      var out = '';
      var i = 0;
      var len = raw.length;
      while (i < len) {
        var ch = raw.charAt(i);
        if (ch === '"' || ch === "'") {
          var quote = ch;
          out += '"';
          i += 1;
          while (i < len) {
            var c = raw.charAt(i);
            if (c === '\\' && i + 1 < len) {
              var next = raw.charAt(i + 1);
              if (quote === "'" && next === "'") {
                out += "'";
              } else {
                out += '\\' + next;
              }
              i += 2;
              continue;
            }
            if (c === quote) {
              i += 1;
              break;
            }
            if (c === '"') {
              out += '\\"';
            } else {
              out += c;
            }
            i += 1;
          }
          out += '"';
        } else if (/[A-Za-z_$]/.test(ch)) {
          var start = i;
          while (i < len && /[A-Za-z0-9_$]/.test(raw.charAt(i))) {
            i += 1;
          }
          var token = raw.slice(start, i);
          var j = i;
          while (j < len && /\s/.test(raw.charAt(j))) j += 1;
          if (raw.charAt(j) === ':') {
            out += '"' + token + '"';
          } else {
            out += token;
          }
        } else {
          out += ch;
          i += 1;
        }
      }
      var parsed = JSON.parse(out);
      return parsed && typeof parsed === 'object' && !Array.isArray(parsed) ? parsed : null;
    } catch (e) {
      return null;
    }
  }

  function formatPlaygroundConfig(val) {
    if (typeof val === 'boolean') return val ? 'true' : 'false';
    if (val === null) return 'null';
    if (typeof val === 'number') return String(val);
    if (typeof val === 'string') {
      return "'" + val.replace(/\\/g, '\\\\').replace(/'/g, "\\'") + "'";
    }
    if (Array.isArray(val)) {
      return '[' + val.map(formatPlaygroundConfig).join(',') + ']';
    }
    if (typeof val === 'object') {
      var parts = [];
      Object.keys(val).forEach(function (k) {
        var keyStr = /^[A-Za-z_$][A-Za-z0-9_$]*$/.test(k) ? k : formatPlaygroundConfig(k);
        parts.push(keyStr + ':' + formatPlaygroundConfig(val[k]));
      });
      return '{' + parts.join(',') + '}';
    }
    return formatPlaygroundConfig(String(val));
  }

  function extractPlaygroundAppUrl(playgroundSrc) {
    if (!playgroundSrc || typeof playgroundSrc !== 'string') return '';
    try {
      var parsed = new URL(playgroundSrc, 'https://ginga.org.br');
      var directApp = parsed.searchParams.get('app');
      if (directApp) return directApp;
      var rawConfig = parsed.searchParams.get('config');
      if (rawConfig) {
        var cfg = parsePlaygroundConfig(rawConfig);
        if (cfg && typeof cfg.app === 'string') {
          return cfg.app;
        }
      }
    } catch (e) {
      var match = playgroundSrc.match(/[?&]app=([^&]+)/);
      if (match) return decodeURIComponent(match[1]);
    }
    return '';
  }

  function deriveOpenPlaygroundUrl(playgroundSrc) {
    if (!playgroundSrc || typeof playgroundSrc !== 'string') return '';
    try {
      var isRelative = playgroundSrc.charAt(0) === '/';
      var parsed = new URL(playgroundSrc, 'https://ginga.org.br');
      var rawConfig = parsed.searchParams.get('config');
      if (!rawConfig) return playgroundSrc;
      var cfg = parsePlaygroundConfig(rawConfig);
      if (!cfg) return playgroundSrc;
      delete cfg.controls;
      var base = isRelative ? parsed.pathname : (parsed.origin + parsed.pathname);
      var keys = Object.keys(cfg).filter(function (k) { return k !== 'playground'; });
      if (keys.length === 1 && keys[0] === 'app' && typeof cfg.app === 'string') {
        return base + '?app=' + cfg.app;
      }
      return base + '?config=' + formatPlaygroundConfig(cfg);
    } catch (e) {
      return playgroundSrc;
    }
  }

  function deriveSourceUrl(playgroundSrc) {
    var appUrl = extractPlaygroundAppUrl(playgroundSrc);
    if (!appUrl) return '';
    var refsMatch = appUrl.match(/^https:\/\/raw\.githubusercontent\.com\/([^/]+)\/([^/]+)\/refs\/heads\/([^/]+)\/(.+)$/);
    if (refsMatch) {
      return 'https://github.com/' + refsMatch[1] + '/' + refsMatch[2] + '/blob/' + refsMatch[3] + '/' + refsMatch[4];
    }
    var branchMatch = appUrl.match(/^https:\/\/raw\.githubusercontent\.com\/([^/]+)\/([^/]+)\/([^/]+)\/(.+)$/);
    if (branchMatch) {
      return 'https://github.com/' + branchMatch[1] + '/' + branchMatch[2] + '/blob/' + branchMatch[3] + '/' + branchMatch[4];
    }
    return appUrl;
  }

  function getPlaygroundLabels(lang) {
    if (lang === 'en') {
      return {
        open: 'Open in Playground',
        source: 'View source',
        loading: 'Loading Ginga Playground...'
      };
    }
    if (lang === 'es') {
      return {
        open: 'Abrir en Playground',
        source: 'Ver código',
        loading: 'Cargando Ginga Playground...'
      };
    }
    return {
      open: 'Abrir no Playground',
      source: 'Ver código',
      loading: 'Carregando Ginga Playground...'
    };
  }

  function getCurrentColorScheme() {
    if (typeof document === 'undefined' || !document.body || typeof document.body.getAttribute !== 'function') {
      return 'default';
    }
    return document.body.getAttribute('data-md-color-scheme') || 'default';
  }

  function postThemeToIframe(iframe) {
    if (!iframe || !iframe.contentWindow || typeof iframe.contentWindow.postMessage !== 'function') return;
    try {
      iframe.contentWindow.postMessage({ type: 'SET_THEME', theme: getCurrentColorScheme() }, '*');
    } catch (e) {
    }
  }

  if (typeof Worker !== 'undefined' && Worker.prototype) {
    var origPostMessage = Worker.prototype.postMessage;
    Worker.prototype.postMessage = function (message, transfer) {
      if (message && message.type === 0 && message.data && Array.isArray(message.data.items)) {
        var currentLang = getCurrentLang();
        message.data.items = message.data.items
          .filter(function (item) {
            return matchesLang(item, currentLang);
          })
          .map(processSearchItem);
      }
      return origPostMessage.apply(this, arguments);
    };
  }

  var originalFetch = window.fetch;
  if (originalFetch) {
    window.fetch = function (resource, init) {
      var url = (typeof resource === 'string' ? resource : (resource && (resource.url || resource.href))) || String(resource || '');
      if (url && url.includes('search.json')) {
        return originalFetch.apply(this, arguments).then(async function (response) {
          try {
            var currentLang = getCurrentLang();
            var clone = response.clone();
            var data = await clone.json();
            if (data && Array.isArray(data.items)) {
              data.items = data.items
                .filter(function (item) {
                  return matchesLang(item, currentLang);
                })
                .map(processSearchItem);
            }
            return new Response(JSON.stringify(data), {
              status: response.status,
              statusText: response.statusText,
              headers: response.headers
            });
          } catch (e) {
            return response;
          }
        });
      }
      return originalFetch.apply(this, arguments);
    };
  }

  function bindPlaygroundTabs(root) {
    if (!root || typeof root.querySelectorAll !== 'function') return;
    var containers = root.querySelectorAll('.ginga-playground-container');
    var labels = getPlaygroundLabels(getCurrentLang());

    containers.forEach(function (container) {
      if (container.getAttribute('data-playground-bound') === 'true') return;
      container.setAttribute('data-playground-bound', 'true');
      var iframe = container.querySelector('iframe.ginga-playground');
      var tabs = Array.prototype.slice.call(container.querySelectorAll('.ginga-playground-tab'));
      if (!iframe || !tabs.length) return;

      var tabsBar = container.querySelector('.ginga-playground-tabs');
      var openLink = null;
      var sourceLink = null;
      var loadingOverlay = null;
      var loadingTimer = null;

      function hideLoading() {
        if (loadingTimer) {
          clearTimeout(loadingTimer);
          loadingTimer = null;
        }
        if (loadingOverlay) {
          loadingOverlay.setAttribute('data-loading', 'false');
          loadingOverlay.hidden = true;
        }
      }

      function showLoading() {
        if (!loadingOverlay) return;
        if (loadingTimer) {
          clearTimeout(loadingTimer);
        }
        loadingOverlay.hidden = false;
        loadingOverlay.setAttribute('data-loading', 'true');
        if (typeof setTimeout === 'function') {
          loadingTimer = setTimeout(hideLoading, 12000);
        }
      }

      function updateActions(playgroundSrc) {
        if (openLink && playgroundSrc) {
          openLink.setAttribute('href', deriveOpenPlaygroundUrl(playgroundSrc));
        }
        if (sourceLink) {
          var srcUrl = deriveSourceUrl(playgroundSrc);
          if (srcUrl) {
            sourceLink.setAttribute('href', srcUrl);
            sourceLink.hidden = false;
          } else {
            sourceLink.hidden = true;
          }
        }
      }

      if (typeof document !== 'undefined' && typeof document.createElement === 'function') {
        if (tabsBar && !tabsBar.querySelector('.ginga-playground-actions')) {
          var actions = document.createElement('div');
          actions.className = 'ginga-playground-actions';

          openLink = document.createElement('a');
          openLink.className = 'ginga-playground-action ginga-playground-open';
          openLink.setAttribute('target', '_blank');
          openLink.setAttribute('rel', 'noopener noreferrer');
          openLink.textContent = labels.open;

          sourceLink = document.createElement('a');
          sourceLink.className = 'ginga-playground-action ginga-playground-source';
          sourceLink.setAttribute('target', '_blank');
          sourceLink.setAttribute('rel', 'noopener noreferrer');
          sourceLink.textContent = labels.source;

          actions.appendChild(openLink);
          actions.appendChild(sourceLink);
          tabsBar.appendChild(actions);
        }

        if (iframe.parentNode && !container.querySelector('.ginga-playground-stage')) {
          var stage = document.createElement('div');
          stage.className = 'ginga-playground-stage';
          iframe.parentNode.insertBefore(stage, iframe);
          stage.appendChild(iframe);

          loadingOverlay = document.createElement('div');
          loadingOverlay.className = 'ginga-playground-loading';
          loadingOverlay.setAttribute('role', 'status');
          loadingOverlay.setAttribute('aria-live', 'polite');

          var spinner = document.createElement('span');
          spinner.className = 'ginga-playground-spinner';
          spinner.setAttribute('aria-hidden', 'true');

          var statusText = document.createElement('span');
          statusText.textContent = labels.loading;

          loadingOverlay.appendChild(spinner);
          loadingOverlay.appendChild(statusText);
          stage.appendChild(loadingOverlay);
          showLoading();
        }
      }

      if (typeof iframe.addEventListener === 'function') {
        iframe.addEventListener('load', function () {
          hideLoading();
          postThemeToIframe(iframe);
        });
      }

      function activateTab(targetTab, focusTab) {
        var nextSrc = targetTab.getAttribute('data-playground-src');
        tabs.forEach(function (t) {
          var isSelected = t === targetTab;
          t.setAttribute('aria-selected', isSelected ? 'true' : 'false');
          t.setAttribute('tabindex', isSelected ? '0' : '-1');
        });
        if (focusTab && typeof targetTab.focus === 'function') {
          targetTab.focus();
        }
        updateActions(nextSrc || iframe.getAttribute('src') || '');
        if (nextSrc && iframe.getAttribute('src') !== nextSrc) {
          showLoading();
          iframe.setAttribute('src', nextSrc);
        }
      }

      var initialTab = tabs[0];
      tabs.forEach(function (t) {
        if (t.getAttribute('aria-selected') === 'true') {
          initialTab = t;
        }
      });
      tabs.forEach(function (t) {
        var isSelected = t === initialTab;
        t.setAttribute('aria-selected', isSelected ? 'true' : 'false');
        t.setAttribute('tabindex', isSelected ? '0' : '-1');
      });
      updateActions((initialTab && initialTab.getAttribute('data-playground-src')) || iframe.getAttribute('src') || '');

      tabs.forEach(function (tab, index) {
        tab.addEventListener('click', function () {
          activateTab(tab, false);
        });
        tab.addEventListener('keydown', function (event) {
          var key = event && event.key;
          var nextIndex = null;
          if (key === 'ArrowRight') {
            nextIndex = (index + 1) % tabs.length;
          } else if (key === 'ArrowLeft') {
            nextIndex = (index - 1 + tabs.length) % tabs.length;
          } else if (key === 'Home') {
            nextIndex = 0;
          } else if (key === 'End') {
            nextIndex = tabs.length - 1;
          }
          if (nextIndex !== null) {
            if (typeof event.preventDefault === 'function') {
              event.preventDefault();
            }
            activateTab(tabs[nextIndex], true);
          }
        });
      });
    });
  }

  function setupThemeAndResizeBridge() {
    if (typeof window !== 'undefined' && typeof window.addEventListener === 'function') {
      window.addEventListener('message', function (event) {
        if (!event || !event.data || event.data.type !== 'RESIZE') return;
        if (event.origin && event.origin !== 'https://ginga.org.br' && event.origin !== window.location.origin) return;
        var nextHeight = Number(event.data.height);
        if (!Number.isFinite(nextHeight)) return;
        var clamped = Math.max(320, Math.min(1200, Math.round(nextHeight)));
        if (typeof document === 'undefined' || typeof document.querySelectorAll !== 'function') return;
        var iframes = document.querySelectorAll('iframe.ginga-playground');
        iframes.forEach(function (frame) {
          if (frame.contentWindow === event.source) {
            frame.style.height = clamped + 'px';
          }
        });
      });
    }

    if (typeof MutationObserver !== 'undefined' && typeof document !== 'undefined' && document.body) {
      var observer = new MutationObserver(function (mutations) {
        for (var i = 0; i < mutations.length; i++) {
          if (mutations[i].attributeName === 'data-md-color-scheme') {
            var iframes = document.querySelectorAll('iframe.ginga-playground');
            iframes.forEach(postThemeToIframe);
            break;
          }
        }
      });
      observer.observe(document.body, { attributes: true, attributeFilter: ['data-md-color-scheme'] });
    }
  }

  function setupConsentReopener() {
    if (typeof document === 'undefined' || typeof document.querySelector !== 'function') return;
    function showConsentIfTargeted() {
      if (window.location && window.location.hash === '#__consent') {
        var el = document.querySelector('[data-md-component="consent"]');
        if (el) el.hidden = false;
      }
    }
    if (typeof window !== 'undefined' && typeof window.addEventListener === 'function') {
      window.addEventListener('hashchange', showConsentIfTargeted);
    }
    if (typeof document.addEventListener === 'function') {
      document.addEventListener('click', function (evt) {
        var target = evt && evt.target;
        var link = target && typeof target.closest === 'function' ? target.closest('a[href="#__consent"]') : null;
        if (link) {
          var el = document.querySelector('[data-md-component="consent"]');
          if (el) el.hidden = false;
        }
      });
    }
    showConsentIfTargeted();
  }

  if (typeof document !== 'undefined' && typeof document.addEventListener === 'function') {
    if (document.readyState === 'loading') {
      document.addEventListener('DOMContentLoaded', function () {
        bindPlaygroundTabs(document);
        setupThemeAndResizeBridge();
        setupConsentReopener();
      });
    } else {
      bindPlaygroundTabs(document);
      setupThemeAndResizeBridge();
      setupConsentReopener();
    }
  }
  if (typeof window !== 'undefined' && window.document$ && typeof window.document$.subscribe === 'function') {
    window.document$.subscribe(function (doc) {
      bindPlaygroundTabs(doc || document);
    });
  }
})();
