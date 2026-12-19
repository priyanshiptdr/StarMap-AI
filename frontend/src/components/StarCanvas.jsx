import React, { useState } from 'react';
import { Eye, EyeOff, Layers, Sparkles } from 'lucide-react';

const StarCanvas = ({ rawImageUrl, processedImageUrl, constellationName, starsCount }) => {
  const [activeView, setActiveView] = useState('processed');

  if (!rawImageUrl && !processedImageUrl) {
    return (
      <div className="glass-panel p-12 rounded-2xl border border-slate-200 dark:border-slate-800 text-center flex flex-col items-center justify-center min-h-[380px]">
        <div className="w-16 h-16 rounded-full bg-slate-100 dark:bg-slate-900 border border-slate-200 dark:border-slate-800 flex items-center justify-center text-slate-400 dark:text-slate-600 mb-4">
          <Sparkles className="w-8 h-8" />
        </div>
        <h3 className="text-lg font-semibold text-slate-700 dark:text-slate-300">No Image Processed Yet</h3>
        <p className="text-xs text-slate-500 dark:text-slate-500 max-w-sm mt-1">
          Upload a night sky image on the left panel to execute Digital Image Processing and view star overlays.
        </p>
      </div>
    );
  }

  const currentImageUrl = activeView === 'processed' ? processedImageUrl : rawImageUrl;

  return (
    <div className="glass-panel p-5 rounded-2xl border border-slate-200 dark:border-slate-800 shadow-xl flex flex-col h-full">
      {/* Header controls */}
      <div className="flex items-center justify-between pb-4 border-b border-slate-200 dark:border-slate-800 mb-4">
        <div>
          <h3 className="text-base font-bold text-slate-900 dark:text-white flex items-center gap-2">
            <Layers className="w-4 h-4 text-blue-500 dark:text-blue-400" />
            Celestial Map Visualizer
          </h3>
          <p className="text-xs text-slate-500 dark:text-slate-400">
            OpenCV Annotations & Star Centroid Overlays
          </p>
        </div>

        {/* View mode toggle */}
        <div className="flex items-center gap-1 bg-slate-100 dark:bg-slate-900 p-1 rounded-xl border border-slate-200 dark:border-slate-800">
          <button
            onClick={() => setActiveView('processed')}
            className={`px-3 py-1.5 rounded-lg text-xs font-semibold flex items-center gap-1.5 transition-all ${
              activeView === 'processed'
                ? 'bg-blue-600 text-white shadow-md'
                : 'text-slate-600 dark:text-slate-400 hover:text-slate-900 dark:hover:text-white'
            }`}
          >
            <Eye className="w-3.5 h-3.5" />
            <span>Annotated Output</span>
          </button>
          <button
            onClick={() => setActiveView('raw')}
            className={`px-3 py-1.5 rounded-lg text-xs font-semibold flex items-center gap-1.5 transition-all ${
              activeView === 'raw'
                ? 'bg-blue-600 text-white shadow-md'
                : 'text-slate-600 dark:text-slate-400 hover:text-slate-900 dark:hover:text-white'
            }`}
          >
            <EyeOff className="w-3.5 h-3.5" />
            <span>Raw Input Image</span>
          </button>
        </div>
      </div>

      {/* Main Image Display Box */}
      <div className="relative flex-1 min-h-[350px] bg-slate-950 rounded-xl overflow-hidden border border-slate-300 dark:border-slate-800 flex items-center justify-center group">
        {currentImageUrl ? (
          <img
            src={currentImageUrl}
            alt="Star detection canvas"
            className="max-h-[420px] w-auto object-contain transition-transform duration-300 group-hover:scale-[1.01]"
          />
        ) : (
          <div className="text-xs text-slate-500">Loading visualization...</div>
        )}

        {/* Floating Overlay Info Badge */}
        <div className="absolute bottom-3 left-3 bg-slate-900/90 backdrop-blur-md px-3.5 py-2 rounded-xl border border-slate-700/80 text-xs flex items-center gap-3 text-white">
          <div>
            <span className="text-slate-400 block text-[10px] uppercase font-medium">Detected Pattern</span>
            <span className="text-amber-300 font-bold">{constellationName || 'Unclassified'}</span>
          </div>
          <div className="w-px h-6 bg-slate-700"></div>
          <div>
            <span className="text-slate-400 block text-[10px] uppercase font-medium">Stars Count</span>
            <span className="text-blue-400 font-bold">{starsCount || 0} Stars</span>
          </div>
        </div>
      </div>
    </div>
  );
};

export default StarCanvas;
