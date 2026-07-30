"use client";

import { useEffect, useMemo, useState } from "react";

type Target = {
  id: string;
  word: string;
  definition: string;
  sentence: string;
};

type PassageChunk = string | { id: string; text: string };

type Passage = {
  id: string;
  level: string;
  label: string;
  title: string;
  timer: number;
  intro: string;
  chunks: PassageChunk[];
  targets: Target[];
  definitionOrder: string[];
};

const passages: Passage[] = [
  {
    id: "dna-puzzle",
    level: "Level 1",
    label: "CET-4 Reading",
    title: "The DNA Puzzle",
    timer: 90,
    intro: "Francis Crick and James Watson close in on one of biology's biggest questions.",
    chunks: [
      "In February 1953, after five weeks of ",
      { id: "intense", text: "intense" },
      " work, Francis Crick and James Watson solved one of biology's most ",
      { id: "fundamental", text: "fundamental" },
      " ",
      { id: "puzzles", text: "puzzles" },
      ": the structure of DNA. Their ",
      { id: "discovery", text: "discovery" },
      ", the double helix, had little to do with Crick's doctoral thesis at Cambridge, but it was the problem that ",
      { id: "fascinated", text: "fascinated" },
      " him most at the time. Other scientists had been closing in on the structure. Crick was, as one of his ",
      { id: "contemporaries", text: "contemporaries" },
      " put it, the sort of chap who was always doing someone else's crossword.",
    ],
    targets: [
      {
        id: "intense",
        word: "intense",
        definition: "very strong or involving a lot of effort",
        sentence: "After five weeks of intense work, Crick and Watson solved the DNA puzzle.",
      },
      {
        id: "fundamental",
        word: "fundamental",
        definition: "basic and very important",
        sentence: "They solved one of biology's most fundamental puzzles.",
      },
      {
        id: "puzzles",
        word: "puzzles",
        definition: "problems that are difficult to solve",
        sentence: "The structure of DNA was one of biology's most fundamental puzzles.",
      },
      {
        id: "discovery",
        word: "discovery",
        definition: "the act of finding or learning something for the first time",
        sentence: "Their discovery, the double helix, changed biology.",
      },
      {
        id: "fascinated",
        word: "fascinated",
        definition: "made someone very interested in something",
        sentence: "The DNA problem fascinated Crick most at the time.",
      },
      {
        id: "contemporaries",
        word: "contemporaries",
        definition: "people who live or work during the same period",
        sentence: "One of Crick's contemporaries described his restless curiosity.",
      },
    ],
    definitionOrder: ["fascinated", "puzzles", "intense", "contemporaries", "fundamental", "discovery"],
  },
  {
    id: "beyond-helix",
    level: "Level 2",
    label: "CET-4 Reading",
    title: "Beyond the Double Helix",
    timer: 100,
    intro: "After DNA, Crick kept moving into new areas of science.",
    chunks: [
      "After the double helix came many more discoveries, often on other scientists' ",
      { id: "turf", text: "turf" },
      ". Crick proposed the ",
      { id: "mechanism", text: "mechanism" },
      " by which DNA was translated into ",
      { id: "protein", text: "protein" },
      " and helped crack the genetic code. He contributed to the understanding of collagen's ",
      { id: "structure", text: "structure" },
      ", devised ",
      { id: "prescient", text: "prescient" },
      " theories of embryonic development and later turned his attention to the neural basis of ",
      { id: "consciousness", text: "consciousness" },
      ". A new biography by Matthew Cobb uses these discoveries to study the mind that produced them.",
    ],
    targets: [
      {
        id: "turf",
        word: "turf",
        definition: "an area of activity that someone knows or controls",
        sentence: "Crick often worked on other scientists' turf.",
      },
      {
        id: "mechanism",
        word: "mechanism",
        definition: "the way a process works or happens",
        sentence: "Crick proposed the mechanism by which DNA was translated into protein.",
      },
      {
        id: "protein",
        word: "protein",
        definition: "a substance in living cells that the body needs to grow and work",
        sentence: "DNA was translated into protein.",
      },
      {
        id: "structure",
        word: "structure",
        definition: "the way the parts of something are arranged",
        sentence: "He contributed to the understanding of collagen's structure.",
      },
      {
        id: "prescient",
        word: "prescient",
        definition: "showing knowledge of what may happen in the future",
        sentence: "He devised prescient theories of embryonic development.",
      },
      {
        id: "consciousness",
        word: "consciousness",
        definition: "the state of being aware of yourself and the world",
        sentence: "He later turned his attention to the neural basis of consciousness.",
      },
    ],
    definitionOrder: ["protein", "consciousness", "turf", "structure", "mechanism", "prescient"],
  },
  {
    id: "dna-race",
    level: "Level 3",
    label: "CET-4 Reading",
    title: "The Race for DNA",
    timer: 100,
    intro: "The discovery was brilliant, but the story behind it was not simple.",
    chunks: [
      "Crick was ",
      { id: "competitive", text: "competitive" },
      ", sometimes ",
      { id: "unscrupulously", text: "unscrupulously" },
      " so, and unafraid of ",
      { id: "offending", text: "offending" },
      " others. In Britain the race to ",
      { id: "determine", text: "determine" },
      " DNA's structure was centred not around Cambridge, but King's College London, where Maurice Wilkins and Rosalind Franklin were taking X-rays of DNA fibres. Crick's and Watson's success ",
      { id: "depended", text: "depended" },
      " in part on data from King's that they used without ",
      { id: "permission", text: "permission" },
      ".",
    ],
    targets: [
      {
        id: "competitive",
        word: "competitive",
        definition: "wanting very much to win or be more successful than others",
        sentence: "Crick was competitive, sometimes in a troubling way.",
      },
      {
        id: "unscrupulously",
        word: "unscrupulously",
        definition: "in a way that is not honest, fair, or morally careful",
        sentence: "The passage says he was sometimes unscrupulously competitive.",
      },
      {
        id: "offending",
        word: "offending",
        definition: "upsetting or annoying someone by what you say or do",
        sentence: "Crick was unafraid of offending others.",
      },
      {
        id: "determine",
        word: "determine",
        definition: "to discover, decide, or calculate something",
        sentence: "Scientists raced to determine DNA's structure.",
      },
      {
        id: "depended",
        word: "depended",
        definition: "needed something in order to happen or succeed",
        sentence: "Their success depended in part on data from King's.",
      },
      {
        id: "permission",
        word: "permission",
        definition: "approval that allows someone to do something",
        sentence: "They used the data without permission.",
      },
    ],
    definitionOrder: ["permission", "determine", "unscrupulously", "depended", "competitive", "offending"],
  },
];

const progressKey = "vocab-hunt-progress";

function getTarget(passage: Passage, id: string) {
  return passage.targets.find((target) => target.id === id);
}

export default function Home() {
  const [activeIndex, setActiveIndex] = useState(0);
  const [selectedWordId, setSelectedWordId] = useState<string | null>(null);
  const [matchedIds, setMatchedIds] = useState<string[]>([]);
  const [misses, setMisses] = useState(0);
  const [streak, setStreak] = useState(0);
  const [bestStreak, setBestStreak] = useState(0);
  const [timeLeft, setTimeLeft] = useState(passages[0].timer);
  const [flash, setFlash] = useState<{ id: string; tone: "right" | "wrong" } | null>(null);
  const [completedPassages, setCompletedPassages] = useState<string[]>([]);

  const passage = passages[activeIndex];
  const matchedCount = matchedIds.length;
  const isComplete = matchedCount === passage.targets.length;
  const score = Math.max(0, matchedCount * 120 + bestStreak * 25 + timeLeft * 2 - misses * 15);
  const accuracy = matchedCount + misses === 0 ? 100 : Math.round((matchedCount / (matchedCount + misses)) * 100);
  const hearts = Math.max(0, 3 - misses);

  const definitionCards = useMemo(
    () => passage.definitionOrder.map((id) => getTarget(passage, id)).filter(Boolean) as Target[],
    [passage],
  );

  useEffect(() => {
    const saved = window.localStorage.getItem(progressKey);
    if (!saved) {
      return;
    }

    try {
      const parsed = JSON.parse(saved) as { completed?: string[] };
      setCompletedPassages(parsed.completed ?? []);
    } catch {
      window.localStorage.removeItem(progressKey);
    }
  }, []);

  useEffect(() => {
    setSelectedWordId(null);
    setMatchedIds([]);
    setMisses(0);
    setStreak(0);
    setBestStreak(0);
    setTimeLeft(passage.timer);
    setFlash(null);
  }, [passage]);

  useEffect(() => {
    if (isComplete || timeLeft <= 0) {
      return;
    }

    const timer = window.setInterval(() => {
      setTimeLeft((value) => Math.max(0, value - 1));
    }, 1000);

    return () => window.clearInterval(timer);
  }, [isComplete, timeLeft]);

  useEffect(() => {
    if (!isComplete) {
      return;
    }

    setCompletedPassages((current) => {
      if (current.includes(passage.id)) {
        return current;
      }

      const next = [...current, passage.id];
      window.localStorage.setItem(progressKey, JSON.stringify({ completed: next }));
      return next;
    });
  }, [isComplete, passage.id]);

  useEffect(() => {
    if (!flash) {
      return;
    }

    const timeout = window.setTimeout(() => setFlash(null), 450);
    return () => window.clearTimeout(timeout);
  }, [flash]);

  function choosePassage(index: number) {
    setActiveIndex(index);
  }

  function resetPassage() {
    setSelectedWordId(null);
    setMatchedIds([]);
    setMisses(0);
    setStreak(0);
    setBestStreak(0);
    setTimeLeft(passage.timer);
    setFlash(null);
  }

  function selectWord(id: string) {
    if (matchedIds.includes(id)) {
      return;
    }
    setSelectedWordId((current) => (current === id ? null : id));
  }

  function chooseDefinition(id: string) {
    if (!selectedWordId || matchedIds.includes(id)) {
      return;
    }

    if (selectedWordId === id) {
      setMatchedIds((current) => [...current, id]);
      setSelectedWordId(null);
      setStreak((current) => {
        const next = current + 1;
        setBestStreak((best) => Math.max(best, next));
        return next;
      });
      setFlash({ id, tone: "right" });
      return;
    }

    setMisses((current) => current + 1);
    setStreak(0);
    setFlash({ id, tone: "wrong" });
  }

  function nextPassage() {
    setActiveIndex((current) => (current + 1) % passages.length);
  }

  return (
    <main className="app-shell">
      <section className="game-header" aria-label="Vocab Hunt">
        <div className="brand-lockup">
          <div className="brand-mark" aria-hidden="true">
            VH
          </div>
          <div>
            <p className="eyebrow">Vocab Hunt</p>
            <h1>Match words in context.</h1>
          </div>
        </div>

        <div className="stat-strip" aria-label="Game stats">
          <div>
            <span>Score</span>
            <strong>{score}</strong>
          </div>
          <div>
            <span>Time</span>
            <strong>{timeLeft}s</strong>
          </div>
          <div>
            <span>Streak</span>
            <strong>{streak}</strong>
          </div>
          <div>
            <span>Lives</span>
            <strong>{hearts}</strong>
          </div>
        </div>
      </section>

      <section className="level-rail" aria-label="Passage levels">
        {passages.map((item, index) => {
          const complete = completedPassages.includes(item.id);
          return (
            <button
              className={`level-pill ${index === activeIndex ? "active" : ""} ${complete ? "complete" : ""}`}
              key={item.id}
              onClick={() => choosePassage(index)}
              type="button"
            >
              <span>{item.level}</span>
              <strong>{item.title}</strong>
              <small>{complete ? "Done" : item.label}</small>
            </button>
          );
        })}
      </section>

      <section className="play-layout">
        <article className="passage-panel" aria-label={`${passage.title} passage`}>
          <div className="panel-heading">
            <div>
              <p className="eyebrow">{passage.label}</p>
              <h2>{passage.title}</h2>
            </div>
            <div className="progress-meter" aria-label={`${matchedCount} of ${passage.targets.length} matched`}>
              <span>{matchedCount}</span>
              <small>/ {passage.targets.length}</small>
            </div>
          </div>

          <p className="passage-intro">{passage.intro}</p>

          <div className="passage-copy">
            {passage.chunks.map((chunk, index) => {
              if (typeof chunk === "string") {
                return <span key={`${passage.id}-text-${index}`}>{chunk}</span>;
              }

              const matched = matchedIds.includes(chunk.id);
              const selected = selectedWordId === chunk.id;
              const tone = flash?.id === chunk.id ? flash.tone : null;
              return (
                <button
                  aria-pressed={selected}
                  className={`word-token ${selected ? "selected" : ""} ${matched ? "matched" : ""} ${tone ?? ""}`}
                  disabled={matched}
                  key={`${passage.id}-${chunk.id}`}
                  onClick={() => selectWord(chunk.id)}
                  type="button"
                >
                  {chunk.text}
                </button>
              );
            })}
          </div>
        </article>

        <aside className="definitions-panel" aria-label="Definitions">
          <div className="panel-heading compact">
            <div>
              <p className="eyebrow">Definitions</p>
              <h2>Pick the meaning.</h2>
            </div>
            <button className="ghost-button" onClick={resetPassage} type="button">
              Reset
            </button>
          </div>

          <div className="definition-grid">
            {definitionCards.map((target) => {
              const matched = matchedIds.includes(target.id);
              const selectedTarget = selectedWordId === target.id;
              const tone = flash?.id === target.id ? flash.tone : null;

              return (
                <button
                  className={`definition-card ${matched ? "matched" : ""} ${selectedTarget ? "candidate" : ""} ${tone ?? ""}`}
                  disabled={matched}
                  key={target.id}
                  onClick={() => chooseDefinition(target.id)}
                  type="button"
                >
                  <span>{target.word}</span>
                  <strong>{target.definition}</strong>
                </button>
              );
            })}
          </div>
        </aside>
      </section>

      <section className={`review-panel ${isComplete ? "visible" : ""}`} aria-live="polite">
        <div>
          <p className="eyebrow">Review</p>
          <h2>{isComplete ? "Passage cleared." : "Keep hunting."}</h2>
        </div>

        <div className="review-stats">
          <div>
            <span>Accuracy</span>
            <strong>{accuracy}%</strong>
          </div>
          <div>
            <span>Misses</span>
            <strong>{misses}</strong>
          </div>
          <div>
            <span>Best streak</span>
            <strong>{bestStreak}</strong>
          </div>
        </div>

        {isComplete ? (
          <>
            <div className="word-review">
              {passage.targets.map((target) => (
                <div className="review-row" key={target.id}>
                  <strong>{target.word}</strong>
                  <span>{target.definition}</span>
                  <small>{target.sentence}</small>
                </div>
              ))}
            </div>
            <button className="primary-button" onClick={nextPassage} type="button">
              Next Passage
            </button>
          </>
        ) : null}
      </section>
    </main>
  );
}
