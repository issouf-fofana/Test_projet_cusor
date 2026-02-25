import { Link } from "react-router-dom";

export default function Home() {
  return (
    <div>
      <section className="relative rounded-2xl overflow-hidden bg-gradient-to-br from-slate-800 via-slate-700 to-blue-900 text-white py-20 md:py-28 px-6">
        <div className="relative z-10 max-w-3xl mx-auto text-center">
          <h1 className="text-4xl md:text-5xl font-bold tracking-tight mb-4">
            Vos services à domicile, simplifiés
          </h1>
          <p className="text-lg md:text-xl text-slate-200 mb-8">
            Ménage, cuisine, repassage, entretien : demandez un devis personnalisé en quelques clics.
          </p>
          <div className="flex flex-wrap justify-center gap-4">
            <Link
              to="/services"
              className="px-6 py-3.5 rounded-xl bg-white text-slate-800 font-semibold hover:bg-slate-100 transition shadow-lg"
            >
              Découvrir nos services
            </Link>
            <Link
              to="/quote"
              className="px-6 py-3.5 rounded-xl border-2 border-white/80 text-white font-semibold hover:bg-white/10 transition"
            >
              Demander un devis
            </Link>
          </div>
        </div>
      </section>

      <section className="py-16 md:py-20">
        <h2 className="text-2xl font-bold text-slate-800 text-center mb-10">Nos prestations</h2>
        <div className="grid md:grid-cols-3 gap-6">
          <div className="bg-white rounded-2xl p-6 shadow-sm border border-slate-100 hover:shadow-md hover:border-slate-200 transition">
            <div className="w-12 h-12 rounded-xl bg-blue-100 text-blue-600 flex items-center justify-center text-2xl mb-4">
              🧹
            </div>
            <h3 className="text-lg font-semibold text-slate-800 mb-2">Ménage</h3>
            <p className="text-slate-600">
              Entretien régulier ou ponctuel de votre logement.
            </p>
          </div>
          <div className="bg-white rounded-2xl p-6 shadow-sm border border-slate-100 hover:shadow-md hover:border-slate-200 transition">
            <div className="w-12 h-12 rounded-xl bg-emerald-100 text-emerald-600 flex items-center justify-center text-2xl mb-4">
              👨‍🍳
            </div>
            <h3 className="text-lg font-semibold text-slate-800 mb-2">Cuisine & Repassage</h3>
            <p className="text-slate-600">
              Préparation des repas et repassage à domicile.
            </p>
          </div>
          <div className="bg-white rounded-2xl p-6 shadow-sm border border-slate-100 hover:shadow-md hover:border-slate-200 transition">
            <div className="w-12 h-12 rounded-xl bg-amber-100 text-amber-600 flex items-center justify-center text-2xl mb-4">
              🏠
            </div>
            <h3 className="text-lg font-semibold text-slate-800 mb-2">Entretien</h3>
            <p className="text-slate-600">
              Petits travaux et entretien de la maison.
            </p>
          </div>
        </div>
      </section>
    </div>
  );
}
