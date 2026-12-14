import { create } from 'zustand';

/** Printed sheets and lists: what is open over the app, and the jobs lined up for the shop list. */
interface BenchState {
  /** Jobs on the shop list. */
  queue: ReadonlySet<string>;
  sheet: { kind: 'prep'; jobs: string[] } | { kind: 'bolts'; title: string; groups: string[] } | null;
  toggleJob: (id: string) => void;
  clearQueue: () => void;
  open: (sheet: NonNullable<BenchState['sheet']>) => void;
  close: () => void;
}

export const useBench = create<BenchState>()((set) => ({
  queue: new Set(),
  sheet: null,
  toggleJob: (id) =>
    set((state) => {
      const queue = new Set(state.queue);
      if (!queue.delete(id)) queue.add(id);
      return { queue };
    }),
  clearQueue: () => set({ queue: new Set() }),
  open: (sheet) => set({ sheet }),
  close: () => set({ sheet: null }),
}));
