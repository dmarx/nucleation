// templates/map.jsx
// The sections the map of a line and the map of a work share: each shows the rows of one of
// views.yaml's queries, for the line or the work the page is about.
import { Doc, Markdown, Table, useRows, useTerm } from "mantle";
import { Codes, Entry, List, Relations } from "./entries.jsx";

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
  <List rows={useRows("open-questions")}>
    {(q) => <>
      <Entry {...q} />{!q.member && " (not a member)"}{": "}
      {q.answers.length > 0 && <>answers offered: <Codes codes={q.answers} /></>}
      {q.answers.length > 0 && q.bearing.length > 0 && "; "}
      {q.bearing.length > 0 && <>bearing on it: <Codes codes={q.bearing} /></>}
      {q.answers.length + q.bearing.length === 0 && "no answer offered, no claim bearing on it"}
    </>}
  </List>
);

export function LoadBearing() {
  const rows = useRows("load-bearing");
  const candidates = rows.filter((m) => m.n >= 5 && m.status === "Proposed").map((m) => m.code);
  return (
    <>
      <List rows={rows}>
        {(m) => <><Entry {...m} />: {m.n} rest on it{m.warrant && `, ${m.warrant}`}</>}
      </List>
      <p>Promotion candidates (Proposed, 5 or more rest on it): {candidates.length ? <Codes codes={candidates} /> : "none"}.</p>
    </>
  );
}

export const Derived = () => (
  <List rows={useRows("derived")}>{(m) => <><Entry {...m} />: {m.n} rest on it</>}</List>
);

export const Readings = () => (
  <List rows={useRows("map-readings")}>{(r) => <><Entry {...r} /> ← <Codes codes={r.by} /></>}</List>
);

export function BlackSheep() {
  const rows = useRows("black-sheep");
  const sheep = rows.filter((m) => m.outside > 0);
  const alone = rows.filter((m) => m.outside === 0);
  if (!rows.length) return <List rows={rows} />;
  return (
    <ul>
      {sheep.map((m) => (
        <li key={m.code}>
          <Doc code={m.code} />: {m.inside} relation(s) inside, {m.outside} outside
          {m.also.length > 0 && `; also on ${m.also.join(", ")}`}: <Markdown inline>{m.title}</Markdown>
        </li>
      ))}
      {alone.length > 0 && <li>No relation at all: <Codes codes={alone.map((m) => m.code)} /></li>}
    </ul>
  );
}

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
              <Doc code={m.code} />, {m.status}
              {kind.length > 0 && <> (<Markdown inline>{kind.join(", ")}</Markdown>)</>}, {m.n} rest on it: <Markdown inline>{m.title}</Markdown>
              {m.links.length > 0 && <> [<Relations links={m.links} />]</>}
              {line && m.also.length > 0 && ` (also: ${m.also.join(", ")})`}
            </li>
          );
        })}
      </ul>
    </section>
  ));
}
