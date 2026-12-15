import { apiFetch } from "@/lib/api";
import type { Note } from "./types";

export function getNotes(): Promise<Note[]> {
  return apiFetch<Note[]>("/notes");
}
