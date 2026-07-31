"use client";

import { useEffect, useMemo, useState } from "react";
import { cet6Passages } from "./passages-cet6-extra";
import { passages as basePassages, type Passage, type Target } from "./passages-data";

type StoredProgress = {
  completed?: string[];
  learned?: string[];
  wrong?: string[];
};

const progressKey = "vocab-hunt-progress";
const passages: Passage[] = [...basePassages, ...cet6Passages];

function getTarget(passage: Passage, id: string) {
  return passage.targets.find((target) => target.id === id);
}

function getWordKey(passageId: string, targetId: string) {
  return `${passageId}:${targetId}`;
}

function findSavedWord(key: string) {
  const [passageId, targetId] = key.split(":");
  const passage = passages.find((item) => item.id === passageId);
  const target = passage ? getTarget(passage, targetId) : undefined;

  if (!passage || !target) {
    return null;
  }

  return { passage, target };
}

function uniqueValues(values: string[]) {
  return Array.from(new Set(values));
}

export default function Home() {
  const [activeIndex, setActiveIndex] = useState(0);
  const [selectedWordId, setSelectedWordId] = useState<string | null>(null);
  const [matchedIds, setMatchedIds] = useState<string[]>([]);
  const [flash, setFlash] = useState<{ id: string; tone: "right" | "wrong" } | null>(null);
  const [hintCorrectId, setHintCorrectId] = useState<string | null>(null);
  const [completedPassages, setCompletedPassages] = useState<string[]>([]);
  const [learnedWordIds, setLearnedWordIds] = useState<string[]>([]);
  const [wrongWordIds, setWrongWordIds] = useState<string[]>([]);
  const [progressLoaded, setProgressLoaded] = useState(false);

  const passage = passages[activeIndex];
  const matchedCount = matchedIds.length;
  const isComplete = matchedCount === passage.targets.length;
  const wrongBookEntries = wrongWordIds.map(findSavedWord).filter(Boolean) as { passage: Passage; target: Target }[];

  const definitionCards = useMemo(
    () => passage.definitionOrder.map((id) => getTarget(passage, id)).filter(Boolean) as Target[],
    [passage],
  );

  useEffect(() => {
    const saved = window.localStorage.getItem(progressKey);
    if (!saved) {
      setProgressLoaded(true);
      return;
    }

    try {
      const parsed = JSON.parse(saved) as StoredProgress;
      const completed = uniqueValues(parsed.completed ?? []).filter((passageId) =>
        passages.some((item) => item.id === passageId),
      );
      const learnedFromCompleted = completed.flatMap((passageId) => {
        const savedPassage = passages.find((item) => item.id === passageId);
        return savedPassage?.targets.map((target) => getWordKey(savedPassage.id, target.id)) ?? [];
      });

      setCompletedPassages(completed);
      setLearnedWordIds(uniqueValues(parsed.learned ?? learnedFromCompleted).filter(findSavedWord));
      setWrongWordIds(uniqueValues(parsed.wrong ?? []).filter(findSavedWord));
    } catch {
      window.localStorage.removeItem(progressKey);
    } finally {
      setProgressLoaded(true);
    }
  }, []);

  useEffect(() => {
    setActiveIndex(Math.floor(Math.random() * passages.length));
  }, []);

  useEffect(() => {
    setSelectedWordId(null);
    setMatchedIds([]);
    setFlash(null);
    setHintCorrectId(null);
  }, [passage]);

  useEffect(() => {
    if (!progressLoaded) {
      return;
    }

    window.localStorage.setItem(
      progressKey,
      JSON.stringify({
        completed: completedPassages,
        learned: learnedWordIds,
        wrong: wrongWordIds,
      }),
    );
  }, [completedPassages, learnedWordIds, progressLoaded, wrongWordIds]);

  useEffect(() => {
    if (!isComplete) {
      return;
    }

    setCompletedPassages((current) => (current.includes(passage.id) ? current : [...current, passage.id]));
  }, [isComplete, passage.id]);

  useEffect(() => {
    if (!isComplete) {
      return;
    }

    const timeout = window.setTimeout(() => {
      setActiveIndex((current) => (current + 1) % passages.length);
    }, 1800);

    return () => window.clearTimeout(timeout);
  }, [isComplete, passage.id]);

  useEffect(() => {
    if (!flash) {
      return;
    }

    const timeout = window.setTimeout(() => setFlash(null), 650);
    return () => window.clearTimeout(timeout);
  }, [flash]);

  function resetPassage() {
    setSelectedWordId(null);
    setMatchedIds([]);
    setFlash(null);
    setHintCorrectId(null);
  }

  function clearWrongWord(key: string) {
    setWrongWordIds((current) => current.filter((item) => item !== key));
  }

  function selectWord(id: string) {
    if (matchedIds.includes(id)) {
      return;
    }
    setHintCorrectId(null);
    setSelectedWordId((current) => (current === id ? null : id));
  }

  function chooseDefinition(id: string) {
    if (!selectedWordId || matchedIds.includes(id)) {
      return;
    }

    if (selectedWordId === id) {
      setMatchedIds((current) => [...current, id]);
      setLearnedWordIds((current) => uniqueValues([...current, getWordKey(passage.id, id)]));
      setSelectedWordId(null);
      setHintCorrectId(null);
      setFlash({ id, tone: "right" });
      return;
    }

    setWrongWordIds((current) => uniqueValues([...current, getWordKey(passage.id, selectedWordId)]));
    setHintCorrectId(selectedWordId);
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
            <h1>Read, match, review.</h1>
          </div>
        </div>

        <div className="stat-strip" aria-label="Learning summary">
          <div>
            <span>Learned Words</span>
            <strong>{learnedWordIds.length}</strong>
          </div>
          <div>
            <span>Wrong Book</span>
            <strong>{wrongWordIds.length}</strong>
          </div>
        </div>
      </section>

      <section className="play-layout">
        <article className="passage-panel" aria-label="Reading passage">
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

        <aside className="side-stack">
          <section className="definitions-panel" aria-label="Definitions">
            <div className="panel-heading compact">
              <div>
                <p className="eyebrow">Definitions</p>
                <h2>Match the meaning.</h2>
              </div>
              <button className="ghost-button" onClick={resetPassage} type="button">
                Reset
              </button>
            </div>

            <div className="definition-grid">
              {definitionCards.map((target, index) => {
                const matched = matchedIds.includes(target.id);
                const tone = flash?.id === target.id ? flash.tone : null;
                const showHint = hintCorrectId === target.id && !matched;
                const label = String.fromCharCode(65 + index);

                return (
                  <button
                    className={`definition-card ${matched ? "matched" : ""} ${showHint ? "answer-hint" : ""} ${tone ?? ""}`}
                    disabled={matched}
                    key={target.id}
                    onClick={() => chooseDefinition(target.id)}
                    type="button"
                  >
                    <span>{matched ? target.word.toLowerCase() : label}</span>
                    <strong>{target.definition}</strong>
                  </button>
                );
              })}
            </div>
          </section>

          <section className="notebook-panel" aria-label="Wrong book">
            <div className="panel-heading compact">
              <div>
                <p className="eyebrow">Wrong Book</p>
                <h2>Missed words</h2>
              </div>
            </div>

            {wrongBookEntries.length > 0 ? (
              <div className="notebook-list">
                {wrongBookEntries.map(({ passage: savedPassage, target }) => {
                  const wordKey = getWordKey(savedPassage.id, target.id);

                  return (
                    <div className="notebook-item" key={wordKey}>
                      <div>
                        <strong>{target.word.toLowerCase()}</strong>
                        <button
                          aria-label={`Clear ${target.word} from wrong book`}
                          className="clear-word-button"
                          onClick={() => clearWrongWord(wordKey)}
                          type="button"
                        >
                          Clear
                        </button>
                      </div>
                      <p>{target.definition}</p>
                    </div>
                  );
                })}
              </div>
            ) : (
              <p className="empty-note">No missed words yet.</p>
            )}
          </section>
        </aside>
      </section>

      <section className={`review-panel ${isComplete ? "visible" : ""}`} aria-live="polite">
        <div>
          <p className="eyebrow">Review</p>
          <h2>{isComplete ? "Passage complete." : "Keep matching."}</h2>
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
