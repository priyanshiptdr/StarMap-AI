import React from 'react';
import { Download, Trash2, Calendar, FileText, Image as ImageIcon } from 'lucide-react';
import { getPdfReportUrl } from '../services/api';

const HistoryTable = ({ historyLogs, onDeleteRecord }) => {
  if (!historyLogs || historyLogs.length === 0) {
    return (
      <div className="glass-panel p-10 text-center rounded-2xl border border-slate-800">
        <FileText className="w-10 h-10 text-slate-600 mx-auto mb-3" />
        <h3 className="text-base font-semibold text-slate-300">No Detection Logs Found</h3>
        <p className="text-xs text-slate-500 mt-1">
          Perform a constellation scan on the Detector page to save logs and generate downloadable PDF reports.
        </p>
      </div>
    );
  }

  return (
    <div className="glass-panel rounded-2xl border border-slate-800 overflow-hidden shadow-xl">
      <div className="overflow-x-auto">
        <table className="w-full text-left text-xs">
          <thead className="bg-slate-900/90 border-b border-slate-800 text-slate-400 font-semibold uppercase tracking-wider">
            <tr>
              <th className="px-5 py-3.5">ID & Date</th>
              <th className="px-5 py-3.5">Image Preview</th>
              <th className="px-5 py-3.5">Detected Constellation</th>
              <th className="px-5 py-3.5">Stars Count</th>
              <th className="px-5 py-3.5">Confidence</th>
              <th className="px-5 py-3.5 text-right">Actions</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-slate-800/60">
            {historyLogs.map((log) => {
              const confidencePercent = (log.confidence_score || 0) * 100;
              const pdfUrl = getPdfReportUrl(log.id);

              return (
                <tr key={log.id} className="hover:bg-slate-800/30 transition-colors">
                  
                  {/* ID & Date */}
                  <td className="px-5 py-4 whitespace-nowrap">
                    <div className="font-semibold text-slate-200">#{log.id}</div>
                    <div className="text-[11px] text-slate-400 flex items-center gap-1 mt-0.5">
                      <Calendar className="w-3 h-3 text-slate-500" />
                      {new Date(log.detected_at).toLocaleDateString()}
                    </div>
                  </td>

                  {/* Thumbnail */}
                  <td className="px-5 py-4 whitespace-nowrap">
                    <div className="w-12 h-12 rounded-lg bg-slate-950 border border-slate-800 overflow-hidden flex items-center justify-center">
                      {log.processed_filename ? (
                        <img
                          src={`/uploads/${log.processed_filename}`}
                          alt="Processed scan preview"
                          className="w-full h-full object-cover"
                        />
                      ) : (
                        <ImageIcon className="w-5 h-5 text-slate-600" />
                      )}
                    </div>
                  </td>

                  {/* Constellation Name */}
                  <td className="px-5 py-4 whitespace-nowrap">
                    <div className="font-bold text-white text-sm">
                      {log.constellation_name || 'Unclassified'}
                    </div>
                    {log.latin_name && (
                      <div className="text-[11px] text-slate-400 italic">
                        {log.latin_name}
                      </div>
                    )}
                  </td>

                  {/* Stars Extracted */}
                  <td className="px-5 py-4 whitespace-nowrap">
                    <span className="px-2.5 py-1 rounded-md bg-slate-800 border border-slate-700 text-slate-300 font-medium">
                      {log.total_stars_detected} Stars
                    </span>
                  </td>

                  {/* Confidence Badge */}
                  <td className="px-5 py-4 whitespace-nowrap">
                    <span className="px-2.5 py-1 rounded-md bg-amber-500/10 border border-amber-500/20 text-amber-400 font-bold">
                      {confidencePercent.toFixed(1)}%
                    </span>
                  </td>

                  {/* Actions */}
                  <td className="px-5 py-4 whitespace-nowrap text-right">
                    <div className="flex items-center justify-end gap-2">
                      <a
                        href={pdfUrl}
                        target="_blank"
                        rel="noopener noreferrer"
                        className="p-2 rounded-lg bg-blue-600/20 hover:bg-blue-600 text-blue-400 hover:text-white transition-all border border-blue-500/30"
                        title="Download PDF Celestial Report"
                      >
                        <Download className="w-4 h-4" />
                      </a>
                      <button
                        onClick={() => onDeleteRecord(log.id)}
                        className="p-2 rounded-lg bg-red-600/10 hover:bg-red-600 text-red-400 hover:text-white transition-all border border-red-500/20"
                        title="Delete record"
                      >
                        <Trash2 className="w-4 h-4" />
                      </button>
                    </div>
                  </td>

                </tr>
              );
            })}
          </tbody>
        </table>
      </div>
    </div>
  );
};

export default HistoryTable;
