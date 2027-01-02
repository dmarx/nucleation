// templates/map.jsx
// The sections the map of a line and the map of a work share: each shows the rows of one of
// views.yaml's queries, for the line or the work the page is about.
import { Entries, Entry, EntryLink, EntryLinks, Markdown, Table, useRows, useTerm } from "mantle";

// A work's members leave out retired entries, so only a line counts them.
const useIsLine = () => useTerm().vocabulary === "lines";

export function Counts() {
  const line = useIsLine();
  return (
    <Table rows={useRows("members")} columns={[
      { header: "scheme", value: "scheme" },
      { header: "in force", value: "in_force" },
      { header: "Proposed", value: "proposed" },
      line && { header: "retired", value: "retired" },
      { header: "other", value: "other" },
      { header: "total", value: "total" },
    ]} />
  );
}

export const OpenQuestions = () => (
  <Entries of={useRows("open-questions")}>
    {(q) => <>
      <Entry />{!q.member && " (not a member)"}{": "}
      {q.answers.length > 0 && <>answers offered: <EntryLinks of={q.answers} /></>}
      {q.answers.length > 0 && q.bearing.length > 0 && "; "}
      {q.bearing.length > 0 && <>bearing on it: <EntryLinks of={q.bearing} /></>}
      {q.answers.length + q.bearing.length === 0 && "no answer offered, no claim bearing on it"}
    </>}
  </Entries>
);

export function LoadBearing() {
  const rows = useRows("load-bearing");
  const candidates = rows.filter((m) => m.n >= 5 && m.status === "Proposed").map((m) => m.code);
  return (
    <>
      <Entries of={rows}>
        {(m) => <><Entry />: {m.n} rest on it{m.warrant && `, ${m.warrant}`}</>}
      </Entries>
      <p>Promotion candidates (Proposed, 5 or more rest on it): {candidates.length ? <EntryLinks of={candidates} /> : "none"}.</p>
    </>
  );
}

export const Derived = () => (
  <Entries of={useRows("derived")}>{(m) => <><Entry />: {m.n} rest on it</>}</Entries>
);

export const Readings = () => (
  <Entries of={useRows("map-readings")}>{(r) => <><Entry /> ← <EntryLinks of={r.by} /></>}</Entries>
);

export function BlackSheep() {
  const rows = useRows("black-sheep");
  const sheep = rows.filter((m) => m.outside > 0);
  const alone = rows.filter((m) => m.outside === 0);
  if (!rows.length) return <Entries of={rows} />;
  return (
    <ul>
      {sheep.map((m) => (
        <li key={m.code}>
          <EntryLink code={m.code} />: {m.inside} relation(s) inside, {m.outside} outside
          {m.also.length > 0 && `; also on ${m.also.join(", ")}`}: <Markdown inline>{m.title}</Markdown>
        </li>
      ))}
      {alone.length > 0 && <li>No relation at all: <EntryLinks of={alone.map((m) => m.code)} /></li>}
    </ul>
  );
}

// What an entry is linked to, by relation: `rests_on CLAIM-1, CLAIM-2; answers QUESTION-3`.
const Links = ({ links }) => links.map(({ relation, codes }, i) => (
  <span key={relation}>{i > 0 && "; "}{relation} <EntryLinks of={codes} /></span>
));

export function AllMembers() {
  const rows = useRows("all-members");
  const line = useIsLine();
  return [...new Set(rows.map((m) => m.scheme))].map((scheme) => (
    <section key={scheme}>
      <h3>{scheme}</h3>
      <ul>
        {rows.filter((m) => m.scheme === scheme).map((m) => {
          const kind = [m.warrant, m.role, m.implied && "ADR-085"].filter(Boolean);
          return (
            <li key={m.code}>
              <EntryLink code={m.code} />, {m.status}
              {kind.length > 0 && <> (<Markdown inline>{kind.join(", ")}</Markdown>)</>}, {m.n} rest on it: <Markdown inline>{m.title}</Markdown>
              {m.links.length > 0 && <> [<Links links={m.links} />]</>}
              {line && m.also.length > 0 && ` (also: ${m.also.join(", ")})`}
            </li>
          );
        })}
      </ul>
    </section>
  ));
}
