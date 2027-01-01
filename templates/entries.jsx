// templates/entries.jsx
// How the templates name entries: each is a small piece of a list item.
import { Doc, Markdown } from "mantle";

/** An entry as the maps name it: its code, its title and its status. */
export const Entry = ({ code, title, status }) => (
  <><Doc code={code} /> — <Markdown inline>{title}</Markdown>{status && <> <em>({status})</em></>}</>
);

/** Codes, each a link, separated by commas. */
export const Codes = ({ codes }) => codes.map((code, i) => [i > 0 && ", ", <Doc key={code} code={code} />]);

/** What an entry is linked to, by relation: `rests_on CLAIM-1, CLAIM-2; answers QUESTION-3`. */
export const Relations = ({ links }) => links.map(({ relation, codes }, i) => (
  <span key={relation}>{i > 0 && "; "}{relation} <Codes codes={codes} /></span>
));

/** A list of rows, or what to say when there are none. */
export const List = ({ rows, empty = "None.", children }) => (
  <ul>{rows.length ? rows.map((row, i) => <li key={i}>{children(row)}</li>) : <li>{empty}</li>}</ul>
);
