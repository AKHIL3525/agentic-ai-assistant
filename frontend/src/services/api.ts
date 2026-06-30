import axios, { AxiosError } from "axios";

import type {
  ChatRequest,
  ChatResponse,
  DeleteSessionResponse,
  Message,
  NewChatResponse,
  Session,
} from "../types/chat";

const apiClient = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL,
  timeout: 30000,
  headers: {
    "Content-Type": "application/json",
  },
});

const fallbackErrorMessage = "Something went wrong. Please try again.";

function normalizeApiError(error: unknown): Error {
  if (axios.isAxiosError(error)) {
    const axiosError = error as AxiosError<{ detail?: string }>;
    const detail = axiosError.response?.data?.detail;

    if (typeof detail === "string" && detail.trim().length > 0) {
      return new Error(detail);
    }

    if (axiosError.message) {
      return new Error(axiosError.message);
    }
  }

  if (error instanceof Error) {
    return error;
  }

  return new Error(fallbackErrorMessage);
}

export async function newChat(): Promise<NewChatResponse> {
  try {
    const { data } = await apiClient.post<NewChatResponse>("/new-chat");
    return data;
  } catch (error) {
    throw normalizeApiError(error);
  }
}

export async function sendMessage(payload: ChatRequest): Promise<ChatResponse> {
  try {
    const { data } = await apiClient.post<ChatResponse>("/chat", payload);
    return data;
  } catch (error) {
    throw normalizeApiError(error);
  }
}

export async function getSessions(): Promise<Session[]> {
  try {
    const { data } = await apiClient.get<Session[]>("/sessions");
    return data;
  } catch (error) {
    throw normalizeApiError(error);
  }
}

export async function getHistory(sessionId: string): Promise<Message[]> {
  try {
    const { data } = await apiClient.get<Message[]>(`/history/${sessionId}`);
    return data;
  } catch (error) {
    throw normalizeApiError(error);
  }
}

export async function deleteSession(sessionId: string): Promise<DeleteSessionResponse> {
  try {
    const { data } = await apiClient.delete<DeleteSessionResponse>(`/session/${sessionId}`);
    return data;
  } catch (error) {
    throw normalizeApiError(error);
  }
}
