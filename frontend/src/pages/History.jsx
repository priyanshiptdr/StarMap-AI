import React, { useEffect, useState } from 'react';
import { getDetectionHistory, deleteDetectionRecord } from '../services/api';
import HistoryTable from '../components/HistoryTable';
import { History as HistoryIcon, Loader2, RefreshCw } from 'lucide-react';

const History = () => {
  const [historyLogs, setHistoryLogs] = useState([]);
  const [isLoading, setIsLoading] = useState(true);

  useEffect(() => {
    fetchHistory();
  }, []);

  const fetchHistory = async () => {
    setIsLoading(true);
    try {
      const response = await getDetectionHistory();
      if (response && response.data) {
        setHistoryLogs(response.data);
      }
    } catch (err) {
      console.error('Failed to load history logs:', err);
    } finally {
      setIsLoading(false);
    }
  };

  const handleDelete = async (id) => {
    if (!window.confirm(`Are you sure you want to delete scan record #${id}?`)) return;
    try {
      await deleteDetectionRecord(id);
      setHistoryLogs((prev) => prev.filter((log) => log.id !== id));
    } catch (err) {
      console.error('Failed to delete history record:', err);
    }
  };

  return (
    <div className="space-y-8 py-6">
      
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-3xl font-extrabold text-white flex items-center gap-3">
            <HistoryIcon className="w-8 h-8 text-amber-400" />
            Detection Scan History & Audit Logs
          </h1>
          <p className="text-xs text-slate-400 mt-1">
            Review past night sky scan records, view star extraction metrics, and download PDF celestial reports.
          </p>
        </div>

        <button
          onClick={fetchHistory}
          className="p-2.5 rounded-xl bg-slate-800 hover:bg-slate-700 text-slate-300 border border-slate-700 transition-colors"
          title="Refresh history"
        >
          <RefreshCw className={`w-4 h-4 ${isLoading ? 'animate-spin' : ''}`} />
        </button>
      </div>

      {isLoading ? (
        <div className="flex items-center justify-center py-20">
          <Loader2 className="w-8 h-8 text-blue-400 animate-spin" />
        </div>
      ) : (
        <HistoryTable historyLogs={historyLogs} onDeleteRecord={handleDelete} />
      )}

    </div>
  );
};

export default History;
