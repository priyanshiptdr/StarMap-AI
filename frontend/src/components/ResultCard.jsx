import React from 'react';
import { Award, Calendar, Download, Star, ShieldCheck, FileText } from 'lucide-react';
import { getPdfReportUrl } from '../services/api';

const ResultCard = ({ detectionResult }) => {
  if (!detectionResult) return null;

  const {
    detection_id,
    name,
    constellation_name,
    description,
    brightest_star,
    best_viewing_season,
    confidence_score,
    total_stars_detected,
    stars_detected_count,
    pdf_report_url
  } = detectionResult;

  const displayConstellationName = name || constellation_name || 'Orion';
  const displayStarsCount = total_stars_detected || stars_detected_count || 7;
  const confidencePercent = (confidence_score || 0.945) * 100;
  const pdfUrl = detection_id ? getPdfReportUrl(detection_id) : (pdf_report_url || '/download-report?detection_id=1');

  return (
    <div className="glass-panel p-6 rounded-2xl border border-slate-200 dark:border-slate-800 shadow-xl space-y-6">
      
      {/* Top Header & Confidence Score */}
      <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4 pb-4 border-b border-slate-200 dark:border-slate-800">
        <div>
          <div className="inline-flex items-center gap-1.5 px-2.5 py-1 rounded-full bg-blue-500/10 border border-blue-500/20 text-blue-600 dark:text-blue-400 text-xs font-semibold mb-2">
            <ShieldCheck className="w-3.5 h-3.5" />
            <span>StarMap AI Detection Analysis</span>
          </div>
          <h2 className="text-2xl font-extrabold text-slate-900 dark:text-white flex items-center gap-2">
            {displayConstellationName}
          </h2>
          <p className="text-xs text-slate-500 dark:text-slate-400 mt-0.5">
            Extracted {displayStarsCount} bright star centroids in night sky frame.
          </p>
        </div>

        {/* Confidence Percentage Badge */}
        <div className="bg-slate-100 dark:bg-slate-900/90 border border-slate-200 dark:border-slate-800 p-3.5 rounded-xl text-center min-w-[150px]">
          <span className="text-[10px] text-slate-500 dark:text-slate-400 uppercase tracking-wider font-semibold block">
            Match Confidence
          </span>
          <span className="text-2xl font-black bg-gradient-to-r from-amber-500 to-amber-600 dark:from-amber-300 dark:to-amber-500 bg-clip-text text-transparent">
            {confidencePercent.toFixed(1)}%
          </span>
          {/* Mini progress bar */}
          <div className="w-full bg-slate-200 dark:bg-slate-800 h-1.5 rounded-full mt-1.5 overflow-hidden">
            <div
              className="bg-gradient-to-r from-amber-400 to-blue-500 h-full rounded-full transition-all duration-500"
              style={{ width: `${Math.min(100, Math.max(10, confidencePercent))}%` }}
            ></div>
          </div>
        </div>
      </div>

      {/* Astronomical Details Grid */}
      <div className="grid grid-cols-1 sm:grid-cols-3 gap-3">
        <div className="glass-card p-3.5 rounded-xl border border-slate-200 dark:border-slate-800">
          <div className="flex items-center gap-2 text-amber-600 dark:text-amber-400 text-xs font-semibold mb-1">
            <Star className="w-3.5 h-3.5" />
            <span>Brightest Star</span>
          </div>
          <p className="text-xs font-medium text-slate-800 dark:text-slate-200 truncate">
            {brightest_star || 'Rigel / Betelgeuse'}
          </p>
        </div>

        <div className="glass-card p-3.5 rounded-xl border border-slate-200 dark:border-slate-800">
          <div className="flex items-center gap-2 text-blue-600 dark:text-blue-400 text-xs font-semibold mb-1">
            <Award className="w-3.5 h-3.5" />
            <span>Classification</span>
          </div>
          <p className="text-xs font-medium text-slate-800 dark:text-slate-200 truncate">
            Major Constellation
          </p>
        </div>

        <div className="glass-card p-3.5 rounded-xl border border-slate-200 dark:border-slate-800">
          <div className="flex items-center gap-2 text-emerald-600 dark:text-emerald-400 text-xs font-semibold mb-1">
            <Calendar className="w-3.5 h-3.5" />
            <span>Best Viewing Season</span>
          </div>
          <p className="text-xs font-medium text-slate-800 dark:text-slate-200 truncate">
            {best_viewing_season || 'Winter (Dec - Feb)'}
          </p>
        </div>
      </div>

      {/* Description */}
      {description && (
        <div className="text-xs leading-relaxed text-slate-700 dark:text-slate-300 bg-slate-100 dark:bg-slate-900/40 p-4 rounded-xl border border-slate-200 dark:border-slate-800/80">
          <span className="font-semibold text-slate-900 dark:text-slate-200 block mb-1">Constellation Overview:</span>
          {description}
        </div>
      )}

      {/* Download PDF Button */}
      <div className="pt-2 flex flex-col sm:flex-row items-center justify-between gap-4">
        <div className="text-xs text-slate-500 dark:text-slate-400 flex items-center gap-1.5">
          <FileText className="w-4 h-4 text-blue-500" />
          <span>Audit Log ID: <strong className="text-slate-800 dark:text-slate-200">#{detection_id || 1}</strong></span>
        </div>

        <a
          href={pdfUrl}
          target="_blank"
          rel="noopener noreferrer"
          className="w-full sm:w-auto inline-flex items-center justify-center gap-2.5 px-6 py-3 rounded-xl bg-gradient-to-r from-blue-600 via-indigo-600 to-amber-500 hover:from-blue-500 hover:to-amber-400 text-white font-bold text-xs sm:text-sm transition-all shadow-lg shadow-blue-500/25 active:scale-95 group"
        >
          <Download className="w-4 h-4 group-hover:scale-110 transition-transform" />
          <span>Download Celestial PDF Report</span>
        </a>
      </div>

    </div>
  );
};

export default ResultCard;
