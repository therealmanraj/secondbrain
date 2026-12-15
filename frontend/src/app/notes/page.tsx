import { Suspense } from "react";
import { NoteList, NoteListSkeleton } from "@/features/notes/components/NoteList";

export default function NotesPage() {
  return (
    <main className="mx-auto w-full max-w-2xl px-6 py-12">
      <h1 className="mb-6 text-2xl font-semibold">Notes</h1>
      {/* Notes are fetched on every request, so they stream in behind a Suspense boundary. */}
      <Suspense fallback={<NoteListSkeleton />}>
        <NoteList />
      </Suspense>
    </main>
  );
}
