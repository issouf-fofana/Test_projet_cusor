import { useEffect, useState } from "react";
import { useParams, Link } from "react-router-dom";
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

export default function ServiceDetail() {
  const { slug } = useParams<{ slug: string }>();
  const [service, setService] = useState<Service | null>(null);

  useEffect(() => {
    if (!slug) return;
    api.get(`/services/${slug}/`).then(({ data }) => setService(data)).catch(() => setService(null));
  }, [slug]);

  if (!service) {
    return (
      <div className="flex items-center justify-center py-20">
        <div className="animate-spin rounded-full h-10 w-10 border-2 border-blue-600 border-t-transparent" />
      </div>
    );
  }

  return (
    <div className="max-w-3xl mx-auto">
      <div className="bg-white rounded-2xl shadow-sm border border-slate-200 overflow-hidden">
        {service.image_url ? (
          <img
            src={service.image_url}
            alt={service.name}
            className="w-full h-64 object-cover"
          />
        ) : (
          <div className="w-full h-64 bg-slate-100 flex items-center justify-center text-6xl">
            🛎️
          </div>
        )}
        <div className="p-6 md:p-8">
          <span className="text-sm text-blue-600 font-medium">{service.category_name || "Service"}</span>
          <h1 className="text-2xl md:text-3xl font-bold text-slate-800 mt-1">{service.name}</h1>
          <p className="text-slate-600 mt-4 whitespace-pre-wrap">{service.description}</p>
          <div className="mt-6 p-4 bg-slate-50 rounded-xl flex flex-wrap items-center gap-4">
            <span className="font-semibold text-blue-600">À partir de {service.base_price} €</span>
            <span className="text-slate-500">Durée estimée : {service.estimated_duration_minutes} min</span>
          </div>
          <Link
            to="/quote"
            className="inline-block mt-6 px-6 py-3 rounded-xl bg-blue-600 text-white font-semibold hover:bg-blue-700 transition"
          >
            Demander un devis
          </Link>
        </div>
      </div>
    </div>
  );
}
