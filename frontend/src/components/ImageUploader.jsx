import React, { useState } from 'react';
import { UploadCloud, Image as ImageIcon, Sparkles, Loader2, RefreshCw } from 'lucide-react';

const ImageUploader = ({ onUpload, isLoading }) => {
  const [selectedFile, setSelectedFile] = useState(null);
  const [previewUrl, setPreviewUrl] = useState(null);
  const [isDragOver, setIsDragOver] = useState(false);

  const handleFileSelect = (file) => {
    if (!file) return;
    setSelectedFile(file);
    const reader = new FileReader();
    reader.onloadend = () => {
      setPreviewUrl(reader.result);
    };
    reader.readAsDataURL(file);
  };

  const handleDrop = (e) => {
    e.preventDefault();
    setIsDragOver(false);
    if (e.dataTransfer.files && e.dataTransfer.files[0]) {
      handleFileSelect(e.dataTransfer.files[0]);
    }
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    if (selectedFile && !isLoading) {
      onUpload(selectedFile);
    }
  };

  const clearSelection = () => {
    setSelectedFile(null);
    setPreviewUrl(null);
  };

  return (
    <div className="glass-panel p-6 rounded-2xl border border-slate-200 dark:border-slate-800 shadow-xl">
      <h2 className="text-xl font-bold text-slate-900 dark:text-white mb-1 flex items-center gap-2">
        <Sparkles className="w-5 h-5 text-amber-500 dark:text-amber-400" />
        Upload Night Sky Image
      </h2>
      <p className="text-xs text-slate-500 dark:text-slate-400 mb-5">
        Upload a clear photograph of stars or a constellation pattern for OpenCV analysis.
      </p>

      <form onSubmit={handleSubmit} className="space-y-4">
        {!previewUrl ? (
          <div
            onDragOver={(e) => { e.preventDefault(); setIsDragOver(true); }}
            onDragLeave={() => setIsDragOver(false)}
            onDrop={handleDrop}
            className={`border-2 border-dashed rounded-xl p-8 text-center cursor-pointer transition-all duration-300 ${
              isDragOver
                ? 'border-blue-500 bg-blue-500/10 scale-[1.01]'
                : 'border-slate-300 dark:border-slate-700 hover:border-blue-500 bg-slate-50 dark:bg-slate-900/40'
            }`}
          >
            <input
              type="file"
              accept="image/*"
              className="hidden"
              id="star-image-input"
              onChange={(e) => handleFileSelect(e.target.files[0])}
            />
            <label htmlFor="star-image-input" className="cursor-pointer block">
              <div className="w-14 h-14 mx-auto mb-3 rounded-full bg-slate-200 dark:bg-slate-800/80 border border-slate-300 dark:border-slate-700 flex items-center justify-center text-blue-600 dark:text-blue-400 group-hover:scale-110 transition-transform">
                <UploadCloud className="w-7 h-7" />
              </div>
              <p className="text-sm font-semibold text-slate-800 dark:text-slate-200">
                Click to browse or drag & drop night sky image
              </p>
              <p className="text-xs text-slate-500 dark:text-slate-400 mt-1">
                Supports PNG, JPG, JPEG, WEBP (Max 15MB)
              </p>
            </label>
          </div>
        ) : (
          <div className="relative rounded-xl overflow-hidden border border-slate-300 dark:border-slate-700 bg-slate-950 max-h-80 flex items-center justify-center">
            <img
              src={previewUrl}
              alt="Night sky preview"
              className="max-h-80 w-auto object-contain"
            />
            <button
              type="button"
              onClick={clearSelection}
              className="absolute top-3 right-3 p-2 rounded-full bg-slate-900/80 text-slate-300 hover:text-white hover:bg-red-600/80 transition-colors"
              title="Remove image"
            >
              <RefreshCw className="w-4 h-4" />
            </button>
          </div>
        )}

        <div className="flex items-center justify-between pt-2">
          {selectedFile && (
            <div className="text-xs text-slate-500 dark:text-slate-400 truncate max-w-[200px]">
              Selected: <span className="text-slate-800 dark:text-slate-200 font-medium">{selectedFile.name}</span>
            </div>
          )}

          <button
            type="submit"
            disabled={!selectedFile || isLoading}
            className={`ml-auto flex items-center gap-2 px-6 py-2.5 rounded-xl font-semibold text-sm transition-all duration-200 shadow-lg ${
              !selectedFile || isLoading
                ? 'bg-slate-200 dark:bg-slate-800 text-slate-400 dark:text-slate-500 cursor-not-allowed border border-slate-300 dark:border-slate-700'
                : 'bg-gradient-to-r from-blue-600 to-amber-500 hover:from-blue-500 hover:to-amber-400 text-white shadow-blue-500/20 active:scale-95'
            }`}
          >
            {isLoading ? (
              <>
                <Loader2 className="w-4 h-4 animate-spin text-white" />
                <span>Processing DIP Engine...</span>
              </>
            ) : (
              <>
                <Sparkles className="w-4 h-4 text-amber-300" />
                <span>Run Constellation Scan</span>
              </>
            )}
          </button>
        </div>
      </form>
    </div>
  );
};

export default ImageUploader;
