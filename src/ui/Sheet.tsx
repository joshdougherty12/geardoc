import { type ReactNode, useEffect, useRef } from 'react';
import { useBench } from '../state/bench';

/** A sheet over the app. Closes with Esc, the back gesture, its button, or a click outside it. */
export function Sheet({ title, children, className }: { title: string; children: ReactNode; className?: string }) {
  const ref = useRef<HTMLDialogElement>(null);
  const close = useBench((state) => state.close);
  useEffect(() => {
    const dialog = ref.current;
    if (!dialog || dialog.open) return;
    dialog.showModal();
    return () => dialog.close();
  }, []);

  // Safari has no light dismiss yet: press and release both outside the box.
  const pressed = useRef(false);
  const outside = (x: number, y: number) => {
    const box = ref.current?.getBoundingClientRect();
    return !!box && (x < box.left || x > box.right || y < box.top || y > box.bottom);
  };
  const native = typeof HTMLDialogElement !== 'undefined' && 'closedBy' in HTMLDialogElement.prototype;

  return (
    <dialog
      ref={ref}
      className={`sheet ${className ?? ''}`}
      aria-labelledby="sheet-title"
      {...{ closedby: 'any' }}
      onClose={close}
      onPointerDown={(event) => {
        pressed.current = outside(event.clientX, event.clientY);
      }}
      onPointerUp={(event) => {
        if (!native && pressed.current && outside(event.clientX, event.clientY)) ref.current?.close();
      }}
    >
      <div className="card-head">
        <h1 id="sheet-title">{title}</h1>
        <button type="button" className="quiet close" aria-label="Close" onClick={() => ref.current?.close()}>
          ×
        </button>
      </div>
      {children}
    </dialog>
  );
}

export const fileName = (title: string) => title.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
