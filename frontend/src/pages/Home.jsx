import React from 'react';
import { Link } from 'react-router-dom';
import { Sparkles, UploadCloud, Eye, Cpu, FileText, ArrowRight, Database } from 'lucide-react';

const Home = () => {
  return (
    <div className="space-y-16 py-8">
      
      {/* Hero Banner Section */}
      <section className="relative glass-panel rounded-3xl p-8 sm:p-14 border border-slate-200 dark:border-slate-800 bg-stars overflow-hidden shadow-2xl transition-colors duration-200">
        <div className="max-w-3xl relative z-10 space-y-6">
          
          {/* Logo & Name Badge */}
          <div className="inline-flex items-center gap-2.5 px-4 py-2 rounded-full bg-blue-500/10 border border-blue-500/20 text-blue-600 dark:text-blue-400 text-xs font-bold">
            <Sparkles className="w-4 h-4 text-amber-500 dark:text-amber-400" />
            <span>StarMap AI — Digital Image Processing System</span>
          </div>

          {/* Project Name & Hero Title */}
          <h1 className="text-4xl sm:text-6xl font-black tracking-tight leading-tight text-slate-900 dark:text-white">
            Detect Night Sky Constellations with{' '}
            <span className="bg-gradient-to-r from-blue-600 via-indigo-600 to-amber-500 dark:from-blue-400 dark:via-amber-300 dark:to-indigo-400 bg-clip-text text-transparent">
              AI & OpenCV
            </span>
          </h1>

          <p className="text-base sm:text-lg text-slate-600 dark:text-slate-300 leading-relaxed font-normal">
            Upload any night sky photograph to automatically detect star centroids using OpenCV image moments, match geometric patterns against catalog templates, and generate comprehensive downloadable PDF reports.
          </p>

          {/* Action Buttons: Upload Image Button */}
          <div className="flex flex-wrap gap-4 pt-4">
            <Link
              to="/detect"
              className="inline-flex items-center gap-3 px-8 py-4 rounded-2xl bg-gradient-to-r from-blue-600 via-indigo-600 to-amber-500 hover:from-blue-500 hover:to-amber-400 text-white font-bold text-base transition-all shadow-xl shadow-blue-500/25 active:scale-95 group"
            >
              <UploadCloud className="w-6 h-6 group-hover:scale-110 transition-transform" />
              <span>Upload Night Sky Image</span>
              <ArrowRight className="w-5 h-5 ml-1" />
            </Link>

            <Link
              to="/about"
              className="inline-flex items-center gap-2.5 px-7 py-4 rounded-2xl bg-slate-100 dark:bg-slate-800/80 hover:bg-slate-200 dark:hover:bg-slate-700 text-slate-800 dark:text-slate-200 font-semibold text-base transition-all border border-slate-200 dark:border-slate-700"
            >
              <FileText className="w-5 h-5 text-blue-500 dark:text-blue-400" />
              <span>Project Documentation</span>
            </Link>
          </div>
        </div>
      </section>

      {/* Features Section */}
      <section className="space-y-8">
        <div className="text-center max-w-2xl mx-auto space-y-3">
          <h2 className="text-3xl font-extrabold text-slate-900 dark:text-white">
            Core Technical Features
          </h2>
          <p className="text-sm text-slate-500 dark:text-slate-400">
            Engineered with a clean, modular computer vision pipeline designed for 3rd-year B.Tech presentation.
          </p>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
          
          {/* Feature 1 */}
          <div className="glass-card p-6 rounded-2xl border border-slate-200 dark:border-slate-800 space-y-4 hover:border-blue-500/40 transition-all duration-300 shadow-lg">
            <div className="w-12 h-12 rounded-xl bg-blue-500/10 border border-blue-500/20 flex items-center justify-center text-blue-600 dark:text-blue-400">
              <Eye className="w-6 h-6" />
            </div>
            <h3 className="text-lg font-bold text-slate-900 dark:text-white">OpenCV Star Extraction</h3>
            <p className="text-xs text-slate-600 dark:text-slate-400 leading-relaxed">
              Gaussian noise filtering, top-hat morphological opening, adaptive binarization, and sub-pixel centroid calculation via OpenCV Image Moments (M10/M00, M01/M00).
            </p>
          </div>

          {/* Feature 2 */}
          <div className="glass-card p-6 rounded-2xl border border-slate-200 dark:border-slate-800 space-y-4 hover:border-amber-500/40 transition-all duration-300 shadow-lg">
            <div className="w-12 h-12 rounded-xl bg-amber-500/10 border border-amber-500/20 flex items-center justify-center text-amber-600 dark:text-amber-400">
              <Cpu className="w-6 h-6" />
            </div>
            <h3 className="text-lg font-bold text-slate-900 dark:text-white">Geometric Pattern Matching</h3>
            <p className="text-xs text-slate-600 dark:text-slate-400 leading-relaxed">
              Normalizes extracted star coordinates into relative scale (0.0 to 1.0) and matches shape invariants against catalog constellations (Orion, Ursa Major, Cassiopeia, Cygnus).
            </p>
          </div>

          {/* Feature 3 */}
          <div className="glass-card p-6 rounded-2xl border border-slate-200 dark:border-slate-800 space-y-4 hover:border-indigo-500/40 transition-all duration-300 shadow-lg">
            <div className="w-12 h-12 rounded-xl bg-indigo-500/10 border border-indigo-500/20 flex items-center justify-center text-indigo-600 dark:text-indigo-400">
              <Database className="w-6 h-6" />
            </div>
            <h3 className="text-lg font-bold text-slate-900 dark:text-white">SQLite Celestial Catalog</h3>
            <p className="text-xs text-slate-600 dark:text-slate-400 leading-relaxed">
              Stores reference constellation templates, star coordinates, brightness ratings, best viewing months, and audit scan history.
            </p>
          </div>

          {/* Feature 4 */}
          <div className="glass-card p-6 rounded-2xl border border-slate-200 dark:border-slate-800 space-y-4 hover:border-emerald-500/40 transition-all duration-300 shadow-lg">
            <div className="w-12 h-12 rounded-xl bg-emerald-500/10 border border-emerald-500/20 flex items-center justify-center text-emerald-600 dark:text-emerald-400">
              <FileText className="w-6 h-6" />
            </div>
            <h3 className="text-lg font-bold text-slate-900 dark:text-white">ReportLab PDF Reports</h3>
            <p className="text-xs text-slate-600 dark:text-slate-400 leading-relaxed">
              Generates downloadable PDF celestial reports containing side-by-side annotated star maps, match confidence ratings, and coordinate data.
            </p>
          </div>

        </div>
      </section>

    </div>
  );
};

export default Home;
