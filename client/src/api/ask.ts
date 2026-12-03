import { AskRequest, AskResponse } from "../types";
import { apiPost } from "./client";


export function askQuestion(question: string): Promise<AskResponse> {
  return apiPost<AskResponse>("/api/ask", { question } satisfies AskRequest);
}