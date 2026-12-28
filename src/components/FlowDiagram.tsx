import React, {useCallback, useEffect, useMemo, useRef, useState} from 'react';
import styles from './FlowDiagram.module.css';

/**
 * FlowDiagram — an interactive, step-through diagram.
 *
 * The learner walks the flow one step at a time (Next / Back, the numbered
 * step buttons, the arrow keys, or Play). Each step highlights the boxes and
 * arrows it is about, sends dots travelling along those arrows to show which
 * way data or control moves, and explains the step in plain words underneath.
 * Clicking a box jumps to the first step that covers it.
 *
 * Coordinates are in viewBox units (default width 640). Keep labels short:
 * the detail belongs in the step text, which is always readable on a phone.
 */

export type NodeKind = 'data' | 'process' | 'model' | 'decision' | 'output' | 'risk' | 'person';

export interface FlowNode {
  id: string;
  label: string;
  /** Optional second line, hidden on narrow screens. */
  sub?: string;
  x: number; // centre
  y: number; // centre
  w?: number;
  h?: number;
  kind?: NodeKind;
}

export interface FlowEdge {
  from: string;
  to: string;
  label?: string;
  dashed?: boolean;
  /** Intermediate points for elbows, e.g. [[320, 40]]. */
  via?: [number, number][];
  /** Draw the arrow both ways. */
  both?: boolean;
  /** Place the label at this point (centred) instead of beside the longest segment. */
  labelPos?: [number, number];
}

export interface FlowStep {
  title: string;
  text: string;
  /** Node ids this step is about. */
  nodes: string[];
  /** Edges this step animates, written "from>to". */
  edges?: string[];
}

interface FlowDiagramProps {
  title: string;
  nodes: FlowNode[];
  edges: FlowEdge[];
  steps: FlowStep[];
  width?: number;
  height: number;
  caption?: string;
}

const KIND_LABEL: Record<NodeKind, string> = {
  data: 'Data',
  process: 'Step',
  model: 'Model',
  decision: 'Decision',
  output: 'Result',
  risk: 'Risk',
  person: 'Person',
};

const DEFAULT_W = 150;
const DEFAULT_H = 54;

function size(n: FlowNode) {
  return {w: n.w ?? DEFAULT_W, h: n.h ?? (n.sub ? 62 : DEFAULT_H)};
}

/** Point where the segment from the box centre towards (tx, ty) leaves the box. */
function exitPoint(n: FlowNode, tx: number, ty: number): [number, number] {
  const {w, h} = size(n);
  const dx = tx - n.x;
  const dy = ty - n.y;
  if (dx === 0 && dy === 0) return [n.x, n.y];
  const sx = Math.abs(dx) > 0 ? w / 2 / Math.abs(dx) : Infinity;
  const sy = Math.abs(dy) > 0 ? h / 2 / Math.abs(dy) : Infinity;
  const s = Math.min(sx, sy);
  return [n.x + dx * s, n.y + dy * s];
}

function edgeGeometry(e: FlowEdge, byId: Record<string, FlowNode>) {
  const a = byId[e.from];
  const b = byId[e.to];
  if (!a || !b) return null;
  const via = e.via ?? [];
  const first = via.length ? via[0] : [b.x, b.y];
  const last = via.length ? via[via.length - 1] : [a.x, a.y];
  const start = exitPoint(a, first[0], first[1]);
  const end = exitPoint(b, last[0], last[1]);
  const pts: [number, number][] = [start, ...via, end];
  const d = pts.map((p, i) => `${i ? 'L' : 'M'}${p[0].toFixed(1)} ${p[1].toFixed(1)}`).join(' ');
  // label anchor: middle of the longest segment
  let best = 0;
  let mid: [number, number] = [(start[0] + end[0]) / 2, (start[1] + end[1]) / 2];
  for (let i = 0; i < pts.length - 1; i++) {
    const len = Math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1]);
    if (len > best) {
      best = len;
      mid = [(pts[i][0] + pts[i + 1][0]) / 2, (pts[i][1] + pts[i + 1][1]) / 2];
    }
  }
  let length = 0;
  for (let i = 0; i < pts.length - 1; i++) length += Math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1]);
  const horizontal = pts.length === 2 && Math.abs(end[1] - start[1]) < Math.abs(end[0] - start[0]);
  // A label wider than the gap between two boxes would overlap them, so lift it above the boxes.
  const labelW = (e.label?.length ?? 0) * 6.6 + 10;
  const lift = horizontal && labelW > best ? Math.max(size(a).h, size(b).h) / 2 + 2 : 0;
  return {d, mid, length, horizontal, lift};
}

function usePrefersReducedMotion() {
  const [reduced, setReduced] = useState(false);
  useEffect(() => {
    if (typeof window === 'undefined' || !window.matchMedia) return;
    const mq = window.matchMedia('(prefers-reduced-motion: reduce)');
    const update = () => setReduced(mq.matches);
    update();
    mq.addEventListener?.('change', update);
    return () => mq.removeEventListener?.('change', update);
  }, []);
  return reduced;
}

export default function FlowDiagram({
  title,
  nodes,
  edges,
  steps,
  width = 640,
  height,
  caption,
}: FlowDiagramProps): React.JSX.Element {
  const [step, setStep] = useState(0);
  const [playing, setPlaying] = useState(false);
  const [compact, setCompact] = useState(false);
  const reduced = usePrefersReducedMotion();
  const wrapRef = useRef<HTMLDivElement>(null);
  const uid = useMemo(() => title.toLowerCase().replace(/[^a-z0-9]+/g, '-').slice(0, 40), [title]);

  const byId = useMemo(() => Object.fromEntries(nodes.map((n) => [n.id, n])), [nodes]);
  const geo = useMemo(() => edges.map((e) => edgeGeometry(e, byId)), [edges, byId]);
  const current = steps[step];
  const activeNodes = new Set(current?.nodes ?? []);
  const activeEdges = new Set(current?.edges ?? []);
  const kinds = Array.from(new Set(nodes.map((n) => n.kind ?? 'process')));
  const [showAll, setShowAll] = useState(false);

  // On a phone the whole diagram is too small to read, so the view zooms to
  // the boxes the current step is about. "Whole diagram" shows everything.
  const viewBox = useMemo(() => {
    const full = {x: 0, y: 0, w: width, h: height};
    if (!compact || showAll || !current) return full;
    const ids = current.nodes.length ? current.nodes : nodes.map((n) => n.id);
    let x0 = Infinity, y0 = Infinity, x1 = -Infinity, y1 = -Infinity;
    ids.forEach((id) => {
      const n = byId[id];
      if (!n) return;
      const {w, h} = size(n);
      x0 = Math.min(x0, n.x - w / 2); x1 = Math.max(x1, n.x + w / 2);
      y0 = Math.min(y0, n.y - h / 2); y1 = Math.max(y1, n.y + h / 2);
    });
    if (!isFinite(x0)) return full;
    const pad = 22;
    let w = Math.max(x1 - x0 + 2 * pad, 360);
    let h = Math.max(y1 - y0 + 2 * pad, 150);
    w = Math.min(w, width); h = Math.min(h, height);
    let x = (x0 + x1) / 2 - w / 2;
    let y = (y0 + y1) / 2 - h / 2;
    x = Math.max(0, Math.min(width - w, x));
    y = Math.max(0, Math.min(height - h, y));
    return {x, y, w, h};
  }, [compact, showAll, current, nodes, byId, width, height]);
  const zoomed = viewBox.w < width || viewBox.h < height;

  // Narrow screens: hide second lines, they are repeated in the step text.
  useEffect(() => {
    const el = wrapRef.current;
    if (!el || typeof ResizeObserver === 'undefined') return;
    const ro = new ResizeObserver((entries) => setCompact(entries[0].contentRect.width < 520));
    ro.observe(el);
    return () => ro.disconnect();
  }, []);

  // Autoplay: advance every 5 s, stop at the last step.
  useEffect(() => {
    if (!playing) return;
    const t = setTimeout(() => {
      if (step >= steps.length - 1) setPlaying(false);
      else setStep((s) => s + 1);
    }, 5000);
    return () => clearTimeout(t);
  }, [playing, step, steps.length]);

  const go = useCallback(
    (i: number) => {
      setPlaying(false);
      setStep(Math.max(0, Math.min(steps.length - 1, i)));
    },
    [steps.length],
  );

  const onKey = (ev: React.KeyboardEvent) => {
    if (ev.key === 'ArrowRight') {
      ev.preventDefault();
      go(step + 1);
    } else if (ev.key === 'ArrowLeft') {
      ev.preventDefault();
      go(step - 1);
    }
  };

  const jumpToNode = (id: string) => {
    const i = steps.findIndex((s) => s.nodes.includes(id));
    if (i >= 0) go(i);
  };

  const togglePlay = () => {
    if (playing) setPlaying(false);
    else {
      if (step >= steps.length - 1) setStep(0);
      setPlaying(true);
    }
  };

  return (
    <figure className={styles.wrapper} ref={wrapRef}>
      <div className={styles.head}>
        <p className={styles.title}>{title}</p>
        <div className={styles.legend} aria-hidden="true">
          {kinds.map((k) => (
            <span key={k} className={styles.legendItem}>
              <span className={`${styles.swatch} ${styles['k_' + k]}`} />
              {KIND_LABEL[k]}
            </span>
          ))}
        </div>
      </div>

      <div
        className={styles.canvas}
        tabIndex={0}
        onKeyDown={onKey}
        aria-label={`${title}. Use the left and right arrow keys to move between steps.`}
      >
        <svg
          viewBox={`${viewBox.x.toFixed(1)} ${viewBox.y.toFixed(1)} ${viewBox.w.toFixed(1)} ${viewBox.h.toFixed(1)}`}
          role="img"
          aria-label={title}
          className={styles.svg}
        >
          <defs>
            <marker id={`${uid}-a`} viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
              <path d="M0 0L10 5L0 10z" className={styles.arrowHead} />
            </marker>
            <marker id={`${uid}-aa`} viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
              <path d="M0 0L10 5L0 10z" className={styles.arrowHeadActive} />
            </marker>
          </defs>

          {edges.map((e, i) => {
            const g = geo[i];
            if (!g) return null;
            const key = `${e.from}>${e.to}`;
            const on = activeEdges.has(key);
            const marker = `url(#${uid}-${on ? 'aa' : 'a'})`;
            return (
              <g key={key + i} className={on ? styles.edgeOn : styles.edge}>
                <path
                  d={g.d}
                  fill="none"
                  strokeDasharray={e.dashed ? '6 5' : undefined}
                  markerEnd={marker}
                  markerStart={e.both ? marker : undefined}
                />
                {on && !reduced
                  ? [0, 1, 2].map((k) => (
                      <circle key={k} r="4.5" className={styles.packet}>
                        <animateMotion
                          dur={`${Math.max(1.2, g.length / 110).toFixed(2)}s`}
                          begin={`${(-k * Math.max(1.2, g.length / 110)) / 3}s`}
                          repeatCount="indefinite"
                          path={g.d}
                        />
                      </circle>
                    ))
                  : null}
                {e.label ? (
                  <text
                    x={e.labelPos ? e.labelPos[0] : g.mid[0]}
                    y={e.labelPos ? e.labelPos[1] : g.horizontal ? g.mid[1] - 9 - g.lift : g.mid[1] + 4}
                    dx={e.labelPos || g.horizontal ? 0 : 8}
                    textAnchor={e.labelPos || g.horizontal ? 'middle' : 'start'}
                    className={on ? styles.edgeLabelOn : styles.edgeLabel}
                  >
                    {e.label}
                  </text>
                ) : null}
              </g>
            );
          })}

          {nodes.map((n) => {
            const {w, h} = size(n);
            const on = activeNodes.has(n.id);
            const kind = n.kind ?? 'process';
            const showSub = !!n.sub && (!compact || zoomed);
            return (
              <g
                key={n.id}
                className={`${styles.node} ${styles['k_' + kind]} ${on ? styles.nodeOn : styles.nodeOff}`}
                onClick={() => jumpToNode(n.id)}
                role="button"
                aria-label={`${n.label}${n.sub ? ', ' + n.sub : ''}`}
              >
                <rect
                  x={n.x - w / 2}
                  y={n.y - h / 2}
                  width={w}
                  height={h}
                  rx={kind === 'data' ? 4 : 10}
                  strokeDasharray={kind === 'decision' ? '5 4' : undefined}
                />
                <text x={n.x} y={showSub ? n.y - 3 : n.y + 5.5} textAnchor="middle" className={styles.nodeLabel}>
                  {n.label}
                </text>
                {showSub ? (
                  <text x={n.x} y={n.y + 16} textAnchor="middle" className={styles.nodeSub}>
                    {n.sub}
                  </text>
                ) : null}
              </g>
            );
          })}
        </svg>
      </div>

      {compact ? (
        <button type="button" className={styles.viewToggle} onClick={() => setShowAll((v) => !v)} aria-pressed={showAll}>
          {showAll ? '⤢ Zoom to this step' : '⤢ Show whole diagram'}
        </button>
      ) : null}

      <div className={styles.controls}>
        <button type="button" className={styles.btn} onClick={() => go(step - 1)} disabled={step === 0} aria-label="Previous step">
          ← Back
        </button>
        <ol className={styles.dots} aria-label="Steps">
          {steps.map((s, i) => (
            <li key={i}>
              <button
                type="button"
                className={i === step ? styles.dotOn : i < step ? styles.dotDone : styles.dot}
                onClick={() => go(i)}
                aria-current={i === step ? 'step' : undefined}
                aria-label={`Step ${i + 1}: ${s.title}`}
              >
                {i + 1}
              </button>
            </li>
          ))}
        </ol>
        <button type="button" className={styles.btn} onClick={togglePlay} aria-pressed={playing}>
          {playing ? '❚❚ Pause' : '▶ Play'}
        </button>
        <button
          type="button"
          className={styles.btnPrimary}
          onClick={() => go(step + 1)}
          disabled={step === steps.length - 1}
          aria-label="Next step"
        >
          Next →
        </button>
      </div>

      <div className={styles.panel} aria-live="polite">
        <p className={styles.stepCount}>
          Step {step + 1} of {steps.length}
        </p>
        <p className={styles.stepTitle}>{current?.title}</p>
        <p className={styles.stepText}>{current?.text}</p>
        {playing ? (
          <div className={styles.timer} key={step}>
            <span />
          </div>
        ) : null}
      </div>

      {caption ? <figcaption className={styles.caption}>{caption}</figcaption> : null}

      {/* Full walkthrough for printing, search engines and anyone who wants it all at once. */}
      <details className={styles.all}>
        <summary>Show all steps as text</summary>
        <ol>
          {steps.map((s, i) => (
            <li key={i}>
              <strong>{s.title}.</strong> {s.text}
            </li>
          ))}
        </ol>
      </details>
    </figure>
  );
}
