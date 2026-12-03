import { MAX_CONTEXT } from "../limits.js";

const MAX_FILE_SIZE = 20 * 1024 * 1024;

export async function readDocument(file) {
  const extension = file.name.split(".").at(-1).toLowerCase();
  if (!["pdf", "txt", "md"].includes(extension)) {
    throw new Error(`${file.name} is not a PDF, TXT, or Markdown file.`);
  }
  if (file.size > MAX_FILE_SIZE) {
    throw new Error(`${file.name} exceeds the 20 MB limit.`);
  }

  let text;
  let pageCount = 0;
  if (extension === "pdf") {
    const [{ getDocument, GlobalWorkerOptions }, { default: workerUrl }] = await Promise.all([
      import("pdfjs-dist"),
      import("pdfjs-dist/build/pdf.worker.min.mjs?url"),
    ]);
    GlobalWorkerOptions.workerSrc = workerUrl;
    const task = getDocument({ data: await file.arrayBuffer(), isEvalSupported: false });
    try {
      const pdf = await task.promise;
      pageCount = pdf.numPages;
      const pages = [];
      let length = 0;
      for (let index = 1; index <= pageCount; index += 1) {
        const page = await pdf.getPage(index);
        const { items } = await page.getTextContent();
        const pageText = items.filter((item) => "str" in item)
          .map((item) => item.str + (item.hasEOL ? "\n" : " ")).join("").trim();
        page.cleanup();
        if (!pageText) continue;
        const excerpt = `[${file.name}, p. ${index}]\n${pageText}`;
        length += excerpt.length + 2;
        if (length > MAX_CONTEXT) throw new Error(`${file.name} contains too much text. Split it into smaller files.`);
        pages.push(excerpt);
      }
      text = pages.join("\n\n");
    } finally {
      await task.destroy();
    }
  } else {
    const body = (await file.text()).trim();
    text = body && `[${file.name}]\n${body}`;
  }

  if (!text) throw new Error(`${file.name} has no extractable text. Scanned PDFs need OCR first.`);
  return { id: crypto.randomUUID(), name: file.name, extension, pageCount, size: file.size, text };
}
