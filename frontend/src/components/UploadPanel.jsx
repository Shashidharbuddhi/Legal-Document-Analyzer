import { useRef } from "react";

export default function UploadPanel({ onUpload, isBusy, status }) {
  const inputRef = useRef(null);

  function handleChange(event) {
    const [file] = event.target.files || [];
    if (file) {
      onUpload(file);
      event.target.value = "";
    }
  }

  return (
    <section className="upload-banner">
      <div>
        <p className="section-kicker">Upload</p>
        <h2>Drop in a contract and get a review-ready analysis</h2>
        <p className="muted">{status}</p>
      </div>
      <div className="upload-actions">
        <button className="primary-button" onClick={() => inputRef.current?.click()} disabled={isBusy}>
          {isBusy ? "Processing..." : "Choose document"}
        </button>
        <p className="file-hint">Supports PDF, DOCX, and TXT</p>
      </div>
      <input ref={inputRef} type="file" accept=".pdf,.docx,.txt" hidden onChange={handleChange} />
    </section>
  );
}

