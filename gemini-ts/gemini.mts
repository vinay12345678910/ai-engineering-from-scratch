import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({});

const prompt: string = "What is machine learning? Explain in simple words.";

const response = await ai.models.generateContent({
    model: "gemini-3.1-flash-lite",
    contents: prompt
});

console.log(response.text);
