import React, { useState } from 'react';
import ImageUploader from '../components/ImageUploader';
import StarCanvas from '../components/StarCanvas';
import ResultCard from '../components/ResultCard';
import { detectConstellation } from '../services/api';
import { AlertCircle, CheckCircle2, Sparkles } from 'lucide-react';

const Detector = () => {
  const [isLoading, setIsLoading] = useState(false);
  const [detectionResult, setDetectionResult] = useState(null);
  const [errorMsg, setErrorMsg] = useState(null);
  const [successMsg, setSuccessMsg] = useState(null);

  const handleUpload = async (file) => {
    setIsLoading(true);
    setErrorMsg(null);
    setSuccessMsg(null);
    try {
      const response = await detectConstellation(file);
      if (response && response.data) {
        setDetectionResult({
          detection_id: response.detection_id,
          ...response.data
        });
        setSuccessMsg(
          `Constellation '${response.data.name || response.data.constellation_name}' recognized successfully with ${(response.data.confidence_score * 100).toFixed(1)}% confidence!`
        );
      }
    } catch (err) {
      console.error(err);
      setErrorMsg(
        err.response?.data?.detail || 'Failed to process night sky image. Make sure the FastAPI backend server is running on http://localhost:8000.'
      );
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="space-y-8 py-6">
      
      {/* Header Title */}
      <div>
        <h1 className="text-3xl font-extrabold text-slate-900 dark:text-white flex items-center gap-3">
          <Sparkles className="w-7 h-7 text-amber-500 dark:text-amber-400" />
          Constellation Detector Dashboard
        </h1>
        <p className="text-xs text-slate-500 dark:text-slate-400 mt-1">
          Upload a night sky photograph to run the OpenCV Digital Image Processing & Pattern Matching Engine.
        </p>
      </div>

      {/* Success Notification Banner */}
      {successMsg && (
        <div className="p-4 rounded-xl bg-emerald-500/10 border border-emerald-500/30 text-emerald-600 dark:text-emerald-400 text-xs flex items-center gap-3 shadow-md animate-fade-in">
          <CheckCircle2 className="w-5 h-5 flex-shrink-0 text-emerald-500" />
          <span className="font-semibold">{successMsg}</span>
        </div>
      )}

      {/* Error Notification Banner */}
      {errorMsg && (
        <div className="p-4 rounded-xl bg-red-500/10 border border-red-500/30 text-red-600 dark:text-red-400 text-xs flex items-center gap-3 shadow-md">
          <AlertCircle className="w-5 h-5 flex-shrink-0 text-red-500" />
          <span className="font-medium">{errorMsg}</span>
        </div>
      )}

      {/* Main Detector Grid */}
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-8">
        
        {/* Left Column: Image Uploader Component */}
        <div className="lg:col-span-5 space-y-6">
          <ImageUploader onUpload={handleUpload} isLoading={isLoading} />
        </div>

        {/* Right Column: Visualizer Canvas Component */}
        <div className="lg:col-span-7">
          <StarCanvas
            rawImageUrl={detectionResult?.image_url}
            processedImageUrl={detectionResult?.processed_image_url}
            constellationName={detectionResult?.name || detectionResult?.constellation_name}
            starsCount={detectionResult?.stars_detected_count || detectionResult?.total_stars_detected}
          />
        </div>

      </div>

      {/* Results Card Section */}
      {detectionResult && (
        <div className="pt-4">
          <ResultCard detectionResult={detectionResult} />
        </div>
      )}

    </div>
  );
};

export default Detector;
