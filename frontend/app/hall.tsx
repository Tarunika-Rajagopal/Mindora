"use client";

import { useRef, useState } from "react";

const titles = ["Lantern Ghost", "Lady in Lilac", "The Swing", "Mirror Guest",
  "Night Tea", "The Stairs", "Moon Visitor", "Candle Hour", "Last Waltz"];

export default function Hall() {
  const [index, setIndex] = useState(0);
  const start = useRef<number | null>(null);
  function turn(delta: number) {
    setIndex(i => (i + delta + titles.length) % titles.length);
  }
  return <section className="hall" aria-label="Haunted Hall art gallery" onKeyDown={e => {
    if (e.key === "ArrowLeft") turn(-1);
    if (e.key === "ArrowRight") turn(1);
  }}>
    <div className="wall" aria-hidden="true" onPointerDown={e => {
      e.currentTarget.setPointerCapture(e.pointerId);
      start.current = e.clientX;
    }} onPointerCancel={() => start.current = null} onPointerUp={e => {
      if (start.current === null) return;
      const distance = e.clientX - start.current;
      start.current = null;
      if (Math.abs(distance) > 35) turn(distance < 0 ? 1 : -1);
      else {
        const box = e.currentTarget.getBoundingClientRect();
        turn(e.clientX < box.left + box.width * .33 ? -1 : 1);
      }
    }}>
      {titles.map((title, i) => {
        const offset = (i - index + 13) % 9 - 4;
        if (Math.abs(offset) > 2) return null;
        return <div key={title} className="painting" style={{
          transform: `translateX(${offset * 121}%) rotateY(${offset * -29}deg)`,
          backgroundImage: `url(/hall/${i}.webp)`,
          opacity: Math.abs(offset) > 1 ? 0 : 1
        }}/>;
      })}
    </div>
    <div className="caption">
      <div><span aria-live="polite">0{index + 1} / 09 &nbsp; · &nbsp; {titles[index]}</span>
        <p>Haunted Hall</p></div>
      <div className="arrows">{[-1,1].map(d =>
        <button key={d} type="button" aria-label={d < 0 ? "Previous painting" : "Next painting"} onClick={() => turn(d)}>
          <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.5" aria-hidden="true" style={{transform:d<0?"rotate(180deg)":undefined}}>
            <path d="M3 12h18m-7-7 7 7-7 7"/>
          </svg>
        </button>)}</div>
    </div>
  </section>;
}
