import React from 'react';
import { Layers, FileText, CheckCircle2 } from 'lucide-react';

const Footer = () => {
  return (
    <footer className="glass-panel border-t border-slate-800 mt-20 py-10">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="grid grid-cols-1 md:grid-cols-3 gap-8 pb-8 border-b border-slate-800">
          
          <div>
            <h3 className="text-lg font-bold text-white mb-2">StarMap AI</h3>
            <p className="text-sm text-slate-400 leading-relaxed">
              A full-stack Digital Image Processing application designed to detect, highlight, and analyze night sky constellations using OpenCV, Python FastAPI, and React.
            </p>
          </div>

          <div>
            <h4 className="text-sm font-semibold uppercase tracking-wider text-slate-300 mb-3">
              Technology Stack
            </h4>
            <ul className="space-y-2 text-xs text-slate-400">
              <li className="flex items-center gap-2">
                <CheckCircle2 className="w-3.5 h-3.5 text-blue-400" />
                <span>OpenCV & NumPy (DIP Centroid & Moment Extraction)</span>
              </li>
              <li className="flex items-center gap-2">
                <CheckCircle2 className="w-3.5 h-3.5 text-amber-400" />
                <span>Python FastAPI (RESTful API & Server Engine)</span>
              </li>
              <li className="flex items-center gap-2">
                <CheckCircle2 className="w-3.5 h-3.5 text-cyan-400" />
                <span>React.js, Tailwind CSS & React Router</span>
              </li>
              <li className="flex items-center gap-2">
                <CheckCircle2 className="w-3.5 h-3.5 text-emerald-400" />
                <span>SQLite Database & ReportLab PDF Generator</span>
              </li>
            </ul>
          </div>

          <div>
            <h4 className="text-sm font-semibold uppercase tracking-wider text-slate-300 mb-3">
              Project Information
            </h4>
            <p className="text-xs text-slate-400 leading-relaxed mb-4">
              B.Tech Computer Science / Data Science 3rd Year Project. Clean architecture with modular separation of concerns.
            </p>
            <div className="inline-flex items-center gap-2 text-xs text-slate-300 bg-slate-800/80 px-3 py-1.5 rounded-lg border border-slate-700">
              <Layers className="w-4 h-4 text-blue-400" />
              <span>Academic Prototype v1.0</span>
            </div>
          </div>

        </div>

        <div className="pt-6 flex flex-col sm:flex-row items-center justify-between gap-4 text-xs text-slate-500">
          <p>© {new Date().getFullYear()} StarMap AI. Built for Academic Presentation.</p>
          <p>Powered by OpenCV & ReportLab Engine</p>
        </div>
      </div>
    </footer>
  );
};

export default Footer;
