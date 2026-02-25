import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import api from "../api/axios";

interface Service {
  id: number;
  name: string;
  slug: string;
  base_price: string;
}

export default function QuoteRequest() {
  const navigate = useNavigate();
  const [services, setServices] = useState<Service[]>([]);
  const [selected, setSelected] = useState<{ serviceId: number; quantity: number }[]>([]);
  const [preferredDate, setPreferredDate] = useState("");
  const [durationHours, setDurationHours] = useState("2");
  const [address, setAddress] = useState("");
  const [city, setCity] = useState("");
  const [postalCode, setPostalCode] = useState("");
  const [comments, setComments] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  useEffect(() => {
    api.get("/services/").then(({ data }) => setServices(data.results ?? data ?? [])).catch(() => {});
  }, []);

  const toggleService = (id: number) => {
    setSelected((prev) => {
      const exists = prev.find((s) => s.serviceId === id);
      if (exists) return prev.filter((s) => s.serviceId !== id);
      return [...prev, { serviceId: id, quantity: 1 }];
    });
  };

  const setQuantity = (serviceId: number, quantity: number) => {
    setSelected((prev) =>
      prev.map((s) => (s.serviceId === serviceId ? { ...s, quantity } : s))
    );
  };

  const estimate = selected.reduce((sum, s) => {
    const svc = services.find((x) => x.id === s.serviceId);
    return sum + (svc ? parseFloat(svc.base_price) * s.quantity : 0);
  }, 0);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError("");
    setLoading(true);
    try {
      await api.post("/quotes/", {
        preferred_date: preferredDate,
        duration_hours: durationHours,
        address: address,
        city: city,
        postal_code: postalCode,
        comments: comments,
        items: selected.map((s) => ({ service: s.serviceId, quantity: s.quantity })),
      });
      navigate("/dashboard");
    } catch (err: unknown) {
      const data = (err as { response?: { data?: Record<string, unknown> } })?.response?.data;
      const msg = data
        ? (typeof data === "string"
            ? data
            : Object.entries(data)
                .map(([k, v]) => (Array.isArray(v) ? v.join(" ") : String(v)))
                .join(" "))
        : "Erreur lors de l'envoi du devis.";
      setError(msg);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="max-w-2xl mx-auto">
      <div className="bg-white rounded-2xl shadow-sm border border-slate-200 overflow-hidden">
        <div className="bg-slate-800 px-6 py-4">
          <h1 className="text-xl font-bold text-white">Demande de devis</h1>
          <p className="text-slate-300 text-sm mt-0.5">Choisissez vos services et indiquez la date et l'adresse</p>
        </div>
        <form onSubmit={handleSubmit} className="p-6 space-y-5">
          {error && (
            <div className="p-3 rounded-lg bg-red-50 border border-red-100 text-red-700 text-sm">
              {error}
            </div>
          )}

          <div>
            <label className="block text-sm font-medium text-slate-700 mb-2">Services</label>
            <div className="space-y-2">
              {services.length === 0 ? (
                <p className="text-slate-500 text-sm">Aucun service disponible. Créez-en depuis l'admin.</p>
              ) : (
                services.map((s) => {
                  const sel = selected.find((x) => x.serviceId === s.id);
                  return (
                    <div
                      key={s.id}
                      className={`flex items-center gap-4 p-3 rounded-xl border transition ${
                        sel ? "bg-blue-50 border-blue-200" : "bg-slate-50 border-slate-100"
                      }`}
                    >
                      <input
                        type="checkbox"
                        checked={!!sel}
                        onChange={() => toggleService(s.id)}
                        className="rounded border-slate-300 text-blue-600 focus:ring-blue-500"
                      />
                      <span className="flex-1 font-medium text-slate-800">{s.name}</span>
                      <span className="text-blue-600 font-semibold">{s.base_price} €</span>
                      {sel && (
                        <input
                          type="number"
                          min={1}
                          value={sel.quantity}
                          onChange={(e) => setQuantity(s.id, parseInt(e.target.value, 10) || 1)}
                          className="w-16 px-2 py-1.5 border border-slate-300 rounded-lg text-center"
                        />
                      )}
                    </div>
                  );
                })
              )}
            </div>
          </div>

          <div className="grid grid-cols-2 gap-4">
            <div>
              <label className="block text-sm font-medium text-slate-700 mb-1">Date souhaitée</label>
              <input
                type="date"
                value={preferredDate}
                onChange={(e) => setPreferredDate(e.target.value)}
                required
                className="w-full px-4 py-2.5 border border-slate-300 rounded-lg focus:ring-2 focus:ring-blue-500 outline-none"
              />
            </div>
            <div>
              <label className="block text-sm font-medium text-slate-700 mb-1">Durée (heures)</label>
              <input
                type="number"
                step="0.5"
                min="0.5"
                value={durationHours}
                onChange={(e) => setDurationHours(e.target.value)}
                required
                className="w-full px-4 py-2.5 border border-slate-300 rounded-lg focus:ring-2 focus:ring-blue-500 outline-none"
              />
            </div>
          </div>

          <div>
            <label className="block text-sm font-medium text-slate-700 mb-1">Adresse</label>
            <input
              type="text"
              value={address}
              onChange={(e) => setAddress(e.target.value)}
              required
              className="w-full px-4 py-2.5 border border-slate-300 rounded-lg focus:ring-2 focus:ring-blue-500 outline-none"
              placeholder="12 rue Example"
            />
          </div>
          <div className="grid grid-cols-2 gap-4">
            <div>
              <label className="block text-sm font-medium text-slate-700 mb-1">Ville</label>
              <input
                type="text"
                value={city}
                onChange={(e) => setCity(e.target.value)}
                className="w-full px-4 py-2.5 border border-slate-300 rounded-lg focus:ring-2 focus:ring-blue-500 outline-none"
              />
            </div>
            <div>
              <label className="block text-sm font-medium text-slate-700 mb-1">Code postal</label>
              <input
                type="text"
                value={postalCode}
                onChange={(e) => setPostalCode(e.target.value)}
                className="w-full px-4 py-2.5 border border-slate-300 rounded-lg focus:ring-2 focus:ring-blue-500 outline-none"
              />
            </div>
          </div>
          <div>
            <label className="block text-sm font-medium text-slate-700 mb-1">Commentaires</label>
            <textarea
              value={comments}
              onChange={(e) => setComments(e.target.value)}
              rows={3}
              className="w-full px-4 py-2.5 border border-slate-300 rounded-lg focus:ring-2 focus:ring-blue-500 outline-none"
              placeholder="Précisions éventuelles..."
            />
          </div>

          {selected.length > 0 && (
            <p className="text-lg font-semibold text-blue-600">
              Estimation : {estimate.toFixed(2)} €
            </p>
          )}

          <button
            type="submit"
            disabled={loading || selected.length === 0}
            className="w-full py-3 rounded-xl bg-blue-600 text-white font-semibold hover:bg-blue-700 focus:ring-2 focus:ring-blue-500 focus:ring-offset-2 disabled:opacity-50 transition"
          >
            {loading ? "Envoi en cours..." : "Envoyer la demande"}
          </button>
        </form>
      </div>
    </div>
  );
}
