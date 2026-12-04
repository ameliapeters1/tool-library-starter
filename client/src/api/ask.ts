import { apiPost } from "./client";

export interface AskResponse {
  answer: string;
}

export const askQuestion = async (question: string) => {
  return apiPost<AskResponse>("/api/ask", {
    question,
  });
};