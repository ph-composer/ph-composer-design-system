/* @ds-bundle: {"format":4,"namespace":"PhComposer","components":[]} */
/* Gallery adapter only. The PH-Composer component cards in this system are static
   HTML renditions styled by components/bundle.css; this script gives the Design System
   gallery the namespace its preview contract expects and nothing else. It does not
   ship, load or execute the PH-Composer UI kit, host actions or Undo. */
window.PhComposer = Object.freeze({ staticRenditions: true });
