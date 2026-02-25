import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import api from "../api/axios";

interface Service {
  id: number;
  name: string;
  slug: string;
  description: string;
  category_name: string;
  base_price: string;
  image_url: string | null;
  estimated_duration_minutes: number;
}

interface Category {
  id: number;
  name: string;
  slug: string;
}

export default function Services() {
  const [services, setServices] = useState<Service[]>([]);
  const [categories, setCategories] = useState<Category[]>([]);
  const [categoryFilter, setCategoryFilter] = useState<string>("");
  const [search, setSearch] = useState("");
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    api
      .get("/categories/")
      .then(({ data }) => {
        const list = Array.isArray(data) ? data : data?.results ?? [];
        setCategories(list);
      })
      .catch(() => setCategories([]));
  }, []);

  useEffect(() => {
    setLoading(true);
    const params: Record<string, string> = {};
    if (categoryFilter) params.category__slug = categoryFilter;
    if (search) params.search = search;
    api
      .get("/services/", { params })
      .then(({ data }) => setServices(data.results ?? data ?? []))
      .catch(() => setServices([]))
      .finally(() => setLoading(false));
  }, [categoryFilter, search]);

  return (
    <div>
      <h1 className="text-2xl font-bold text-slate-800 mb-6">Nos services</h1>

      <div className="flex flex-wrap gap-3 mb-8">
        <input
          type="text"
          placeholder="Rechercher..."
          value={search}
          onChange={(e) => setSearch(e.target.value)}
          className="px-4 py-2.5 border border-slate-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-blue-500 outline-none w-64"
        />
        <select
          value={categoryFilter}
          onChange={(e) => setCategoryFilter(e.target.value)}
          className="px-4 py-2.5 border border-slate-300 rounded-lg focus:ring-2 focus:ring-blue-500 outline-none"
        >
          <option value="">Toutes les catégories</option>
          {(categories || []).map((c) => (
            <option key={c.id} value={c.slug}>{c.name}</option>
          ))}
        </select>
      </div>

      {loading ? (
        <div className="flex justify-center py-16">
          <div className="animate-spin rounded-full h-10 w-10 border-2 border-blue-600 border-t-transparent" />
        </div>
      ) : (
        <div className="grid sm:grid-cols-2 lg:grid-cols-3 gap-6">
          {services.map((s) => (
            <Link
              key={s.id}
              to={`/services/${s.slug}`}
              className="block bg-white rounded-xl shadow-sm border border-slate-200 overflow-hidden hover:shadow-md hover:border-slate-300 transition"
            >
              {s.image_url ? (
                <img src={s.image_url} alt={s.name} className="w-full h-48 object-cover" />
              ) : (
                <div className="w-full h-48 bg-slate-100 flex items-center justify-center text-5xl">
                  🛎️
                </div>
              )}
              <div className="p-5">
                <span className="text-sm text-blue-600 font-medium">{s.category_name || "Service"}</span>
                <h2 className="text-lg font-semibold text-slate-800 mt-1">{s.name}</h2>
                <p className="text-slate-600 text-sm mt-2 line-clamp-2">{s.description}</p>
                <p className="mt-3 text-blue-600 font-semibold">
                  À partir de {s.base_price} € · {s.estimated_duration_minutes} min
                </p>
              </div>
            </Link>
          ))}
        </div>
      )}
      {!loading && services.length === 0 && (
        <p className="text-center text-slate-500 py-12">Aucun service pour le moment.</p>
      )}
    </div>
  );
}
