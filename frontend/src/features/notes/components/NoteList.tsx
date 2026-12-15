import { getNotes } from "../api";

export async function NoteList() {
  const notes = await getNotes();

  if (notes.length === 0) {
    return <p className="text-zinc-500">No notes yet.</p>;
  }

  return (
    <ul className="flex flex-col gap-3">
      {notes.map((note) => (
        <li key={note.id} className="rounded-lg border border-zinc-200 p-4 dark:border-zinc-800">
          <h2 className="font-medium">{note.title}</h2>
          {note.content && (
            <p className="mt-1 text-sm text-zinc-600 dark:text-zinc-400">{note.content}</p>
          )}
        </li>
      ))}
    </ul>
  );
}

export function NoteListSkeleton() {
  return <p className="text-zinc-500">Loading notes…</p>;
}
