import React, { useEffect, useState } from 'react';
import { getConstellations } from '../services/api';
import { BookOpen, Star, Calendar, Award, Loader2, Sparkles } from 'lucide-react';

const Library = () => {
  const [constellations, setConstellations] = useState([]);
  const [isLoading, setIsLoading] = useState(true);
  const [selectedConstellation, setSelectedConstellation] = useState(null);

  useEffect(() => {
    fetchLibrary();
  }, []);

  const fetchLibrary = async () => {
    setIsLoading(true);
    try {
      const response = await getConstellations();
      if (response && response.data) {
        setConstellations(response.data);
      }
    } catch (err) {
      console.error('Failed to load constellations:', err);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="space-y-8 py-6">
      
      <div>
        <h1 className="text-3xl font-extrabold text-white flex items-center gap-3">
          <BookOpen className="w-8 h-8 text-blue-400" />
          Constellation Encyclopedia & Reference Catalog
        </h1>
        <p className="text-xs text-slate-400 mt-1">
          Explore reference star templates stored in the SQLite database used for shape matching.
        </p>
      </div>

      {isLoading ? (
        <div className="flex items-center justify-center py-20">
          <Loader2 className="w-8 h-8 text-blue-400 animate-spin" />
        </div>
      ) : (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {constellations.map((item) => (
            <div
              key={item.id}
              className="glass-panel p-6 rounded-2xl border border-slate-800 hover:border-blue-500/50 transition-all duration-300 space-y-4 shadow-xl flex flex-col justify-between group"
            >
              <div className="space-y-3">
                <div className="flex items-center justify-between">
                  <span className="px-2.5 py-1 rounded-full bg-blue-500/10 border border-blue-500/20 text-blue-400 text-[11px] font-bold">
                    {item.abbreviation}
                  </span>
                  <span className="text-xs text-slate-400 flex items-center gap-1">
                    <Star className="w-3.5 h-3.5 text-amber-400 fill-amber-400" />
                    {item.main_stars_count} Main Stars
                  </span>
                </div>

                <h3 className="text-xl font-bold text-white group-hover:text-amber-300 transition-colors">
                  {item.name}
                </h3>
                <p className="text-xs text-slate-400 italic">
                  {item.latin_name}
                </p>

                <p className="text-xs text-slate-300 leading-relaxed line-clamp-3">
                  {item.description}
                </p>
              </div>

              <div className="pt-4 border-t border-slate-800 space-y-2 text-xs">
                <div className="flex items-center justify-between text-slate-400">
                  <span className="flex items-center gap-1 text-slate-400">
                    <Star className="w-3.5 h-3.5 text-amber-400" /> Brightest:
                  </span>
                  <span className="text-slate-200 font-medium truncate max-w-[140px]">
                    {item.brightest_star}
                  </span>
                </div>

                <div className="flex items-center justify-between text-slate-400">
                  <span className="flex items-center gap-1 text-slate-400">
                    <Calendar className="w-3.5 h-3.5 text-emerald-400" /> Best View:
                  </span>
                  <span className="text-slate-200 font-medium">
                    {item.best_viewing_month}
                  </span>
                </div>
              </div>

            </div>
          ))}
        </div>
      )}

    </div>
  );
};

export default Library;
