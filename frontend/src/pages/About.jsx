import React from 'react';
import { Info, Code2, Cpu, Database, FileText } from 'lucide-react';

const About = () => {
  return (
    <div className="space-y-12 py-8 max-w-5xl mx-auto">
      
      {/* Header Banner */}
      <div className="text-center space-y-3">
        <div className="inline-flex items-center gap-2 px-3 py-1.5 rounded-full bg-blue-500/10 border border-blue-500/20 text-blue-600 dark:text-blue-400 text-xs font-bold">
          <Info className="w-4 h-4 text-blue-500" />
          <span>Academic Capstone Overview</span>
        </div>
        <h1 className="text-4xl font-extrabold text-slate-900 dark:text-white">
          About StarMap AI
        </h1>
        <p className="text-sm text-slate-600 dark:text-slate-400 max-w-2xl mx-auto">
          A Digital Image Processing (DIP) and Computer Vision application built for 3rd-year B.Tech students to demonstrate star centroid extraction, geometric pattern matching, and automated PDF report generation.
        </p>
      </div>

      {/* Tech Stack Grid */}
      <section className="glass-panel p-8 rounded-3xl border border-slate-200 dark:border-slate-800 space-y-6 shadow-xl">
        <h2 className="text-xl font-bold text-slate-900 dark:text-white flex items-center gap-2">
          <Code2 className="w-5 h-5 text-blue-500" />
          Core Tech Stack
        </h2>

        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
          <div className="glass-card p-4 rounded-xl border border-slate-200 dark:border-slate-800 space-y-2">
            <span className="text-xs font-bold uppercase text-blue-600 dark:text-blue-400">Frontend UI</span>
            <h3 className="font-bold text-slate-900 dark:text-white text-base">React.js & Tailwind CSS</h3>
            <p className="text-xs text-slate-600 dark:text-slate-400">
              Vite bundler, React Router for single page navigation, Tailwind CSS for dark/light themes, and Axios for HTTP backend requests.
            </p>
          </div>

          <div className="glass-card p-4 rounded-xl border border-slate-200 dark:border-slate-800 space-y-2">
            <span className="text-xs font-bold uppercase text-amber-600 dark:text-amber-400">Backend API</span>
            <h3 className="font-bold text-slate-900 dark:text-white text-base">Python & FastAPI</h3>
            <p className="text-xs text-slate-600 dark:text-slate-400">
              Asynchronous FastAPI web framework providing RESTful API endpoints for image processing, catalog management, and PDF serving.
            </p>
          </div>

          <div className="glass-card p-4 rounded-xl border border-slate-200 dark:border-slate-800 space-y-2">
            <span className="text-xs font-bold uppercase text-indigo-600 dark:text-indigo-400">Computer Vision</span>
            <h3 className="font-bold text-slate-900 dark:text-white text-base">OpenCV & NumPy</h3>
            <p className="text-xs text-slate-600 dark:text-slate-400">
              Noise filtering, morphological top-hat transformation, contour extraction, image spatial moments, and geometric shape alignment.
            </p>
          </div>

          <div className="glass-card p-4 rounded-xl border border-slate-200 dark:border-slate-800 space-y-2">
            <span className="text-xs font-bold uppercase text-emerald-600 dark:text-emerald-400">Database</span>
            <h3 className="font-bold text-slate-900 dark:text-white text-base">SQLite Database</h3>
            <p className="text-xs text-slate-600 dark:text-slate-400">
              Lightweight file-based SQLite database storing reference constellation star patterns and historical scan logs.
            </p>
          </div>

          <div className="glass-card p-4 rounded-xl border border-slate-200 dark:border-slate-800 space-y-2">
            <span className="text-xs font-bold uppercase text-rose-600 dark:text-rose-400">PDF Generator</span>
            <h3 className="font-bold text-slate-900 dark:text-white text-base">ReportLab Engine</h3>
            <p className="text-xs text-slate-600 dark:text-slate-400">
              Python ReportLab library compiling PDF celestial audit reports complete with annotated images and coordinate tables.
            </p>
          </div>

          <div className="glass-card p-4 rounded-xl border border-slate-200 dark:border-slate-800 space-y-2">
            <span className="text-xs font-bold uppercase text-purple-600 dark:text-purple-400">State & Storage</span>
            <h3 className="font-bold text-slate-900 dark:text-white text-base">localStorage Theme</h3>
            <p className="text-xs text-slate-600 dark:text-slate-400">
              Persists user theme preferences (Dark / Light Mode) seamlessly across browser sessions.
            </p>
          </div>
        </div>
      </section>

      {/* DIP Pipeline Math & Logic */}
      <section className="glass-panel p-8 rounded-3xl border border-slate-200 dark:border-slate-800 space-y-6 shadow-xl">
        <h2 className="text-xl font-bold text-slate-900 dark:text-white flex items-center gap-2">
          <Cpu className="w-5 h-5 text-amber-500" />
          Digital Image Processing (DIP) Pipeline
        </h2>

        <div className="space-y-4 text-xs text-slate-700 dark:text-slate-300 leading-relaxed">
          <div className="p-4 rounded-xl bg-slate-100 dark:bg-slate-900/60 border border-slate-200 dark:border-slate-800 space-y-2">
            <h4 className="font-bold text-sm text-slate-900 dark:text-white">Step 1: Preprocessing & Binarization</h4>
            <p>
              The raw night sky photograph is converted to 8-bit Grayscale. A 5x5 Gaussian Blur eliminates high-frequency sensor noise. Morphological Top-Hat opening extracts bright star points while suppressing non-uniform background light pollution.
            </p>
          </div>

          <div className="p-4 rounded-xl bg-slate-100 dark:bg-slate-900/60 border border-slate-200 dark:border-slate-800 space-y-2">
            <h4 className="font-bold text-sm text-slate-900 dark:text-white">Step 2: Sub-Pixel Centroid Extraction (OpenCV Moments)</h4>
            <p>
              Using OpenCV contour detection and spatial moments, precise star centroid coordinates are calculated:
            </p>
            <div className="p-3 bg-slate-200 dark:bg-slate-950 rounded-lg text-blue-700 dark:text-amber-300 font-mono text-[11px]">
              Centroid X = M_10 / M_00 , Centroid Y = M_01 / M_00
            </div>
          </div>

          <div className="p-4 rounded-xl bg-slate-100 dark:bg-slate-900/60 border border-slate-200 dark:border-slate-800 space-y-2">
            <h4 className="font-bold text-sm text-slate-900 dark:text-white">Step 3: Geometric Pattern Matching & Procrustes Alignment</h4>
            <p>
              Extracted centroids are normalized into relative scale (0.0 to 1.0). The shape similarity engine tests candidate star subsets against catalog templates (Orion, Ursa Major, Cassiopeia, Cygnus, Scorpius, Leo) using rigid rotational transformations and outputs a confidence score percentage.
            </p>
          </div>
        </div>
      </section>

      {/* Academic Credits Footer */}
      <div className="glass-panel p-6 rounded-2xl border border-slate-200 dark:border-slate-800 text-center space-y-2">
        <p className="text-xs font-semibold text-slate-700 dark:text-slate-300">
          StarMap AI — Designed & Built for B.Tech Computer Science / Data Science 3rd Year Capstone Presentation
        </p>
        <p className="text-[11px] text-slate-500 dark:text-slate-400">
          Clean, modular architecture separating Frontend UI, Backend REST APIs, OpenCV Algorithms, and SQLite Database.
        </p>
      </div>

    </div>
  );
};

export default About;
