import { useEffect, useState } from 'react';
import { useSim } from '../state/store';

/**
 * The rules' answer to the last action, over the 3D view. Always in the page as a
 * polite live region, so screen readers hear each new message once.
 */
export function Notice() {
  const notice = useSim((state) => state.notice);
  const [shown, setShown] = useState<number | null>(null);
  useEffect(() => {
    if (!notice) return;
    setShown(notice.serial);
    if (notice.tone === 'blocked') return;
    const timer = window.setTimeout(() => setShown((current) => (current === notice.serial ? null : current)), 6000);
    return () => window.clearTimeout(timer);
  }, [notice]);
  const visible = !!notice && shown === notice.serial;
  return (
    <p role="status" className={`notice${visible ? ` notice-${notice.tone}` : ' notice-idle'}`}>
      {visible ? notice.text : ''}
    </p>
  );
}
