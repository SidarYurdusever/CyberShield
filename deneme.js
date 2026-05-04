import React, { useState, useMemo } from 'react';
import { Search, Lock, Unlock, Shield, Database } from 'lucide-react';

const SecureDataDashboard = () => {
  // Projenizdeki Python mantığına uygun örnek veri seti
  const [sampleData] = useState([
    { id: "101", name: "Ahmet Yılmaz", location: "Beyoğlu", host_id: "77215" },
    { id: "102", name: "Ayşe Demir", location: "Kadıköy", host_id: "88321" },
    { id: "103", name: "Mehmet Can", location: "Fatih", host_id: "12904" },
    { id: "104", name: "Merve Kaya", location: "Şişli", host_id: "33401" },
  ]);

  const [searchLeft, setSearchLeft] = useState("");
  const [searchRight, setSearchRight] = useState("");

  // encryption.py'deki encrypt_data ve hash_data fonksiyonlarını simüle eder
  const simulateEncryption = (text) => `gAAAAABm${btoa(text).substring(0, 10)}...`;
  const simulateHashing = (text) => `hash_${text.split('').reduce((a,b)=>a+b.charCodeAt(0),0).toString(16)}`;

  // Verileri her iki görünüm için hazırla
  const processedData = useMemo(() => {
    return sampleData.map(item => ({
      ...item,
      name_enc: simulateEncryption(item.name), // AES simülasyonu
      host_hash: simulateHashing(item.host_id) // SHA-256 simülasyonu
    }));
  }, [sampleData]);

  // Sol Panel Filtreleme (Şifreli veri üzerinde arama)
  const filteredLeft = processedData.filter(item => 
    item.name_enc.toLowerCase().includes(searchLeft.toLowerCase()) ||
    item.location.toLowerCase().includes(searchLeft.toLowerCase())
  );

  // Sağ Panel Filtreleme (Gerçek veri üzerinde arama)
  const filteredRight = processedData.filter(item => 
    item.name.toLowerCase().includes(searchRight.toLowerCase()) ||
    item.location.toLowerCase().includes(searchRight.toLowerCase())
  );

  return (
    <div className="p-8 bg-slate-950 min-h-screen text-slate-200">
      <div className="max-w-7xl mx-auto grid grid-cols-1 md:grid-cols-2 gap-8">
        
        {/* SOL KUTU: ŞİFRELİ (VERİTABANI) GÖRÜNÜMÜ */}
        <div className="bg-slate-900 rounded-2xl border border-red-900/30 p-6 shadow-2xl">
          <div className="flex items-center justify-between mb-6">
            <h2 className="flex items-center gap-2 text-red-400 font-bold uppercase tracking-widest text-sm">
              <Lock size={18} /> Veritabanı Görünümü (Ciphertext)
            </h2>
            <span className="text-[10px] bg-red-500/10 text-red-500 px-2 py-1 rounded border border-red-500/20">DB ADMIN</span>
          </div>
          
          <div className="relative mb-4">
            <Search className="absolute left-3 top-2.5 text-slate-500" size={18} />
            <input 
              className="w-full bg-slate-950 border border-slate-700 rounded-lg py-2 pl-10 pr-4 text-sm focus:border-red-500 outline-none"
              placeholder="Şifreli veri içinde ara..."
              onChange={(e) => setSearchLeft(e.target.value)}
            />
          </div>

          <div className="space-y-3">
            {filteredLeft.map(row => (
              <div key={row.id} className="p-3 bg-slate-950 rounded-lg border border-slate-800 text-xs font-mono">
                <div className="text-pink-500 mb-1">Host: {row.name_enc}</div>
                <div className="text-slate-500 italic">ID: {row.host_hash}</div>
                <div className="text-slate-400 mt-2">Konum: {row.location}</div>
              </div>
            ))}
          </div>
        </div>

        {/* SAĞ KUTU: ŞİFRELENMEMİŞ (YÖNETİCİ) GÖRÜNÜMÜ */}
        <div className="bg-slate-900 rounded-2xl border border-emerald-900/30 p-6 shadow-2xl">
          <div className="flex items-center justify-between mb-6">
            <h2 className="flex items-center gap-2 text-emerald-400 font-bold uppercase tracking-widest text-sm">
              <Unlock size={18} /> Yönetici Görünümü (Plaintext)
            </h2>
            <span className="text-[10px] bg-emerald-500/10 text-emerald-500 px-2 py-1 rounded border border-emerald-500/20">AUTHORIZED</span>
          </div>

          <div className="relative mb-4">
            <Search className="absolute left-3 top-2.5 text-slate-500" size={18} />
            <input 
              className="w-full bg-slate-950 border border-slate-700 rounded-lg py-2 pl-10 pr-4 text-sm focus:border-emerald-500 outline-none"
              placeholder="Gerçek isimle ara..."
              onChange={(e) => setSearchRight(e.target.value)}
            />
          </div>

          <div className="space-y-3">
            {filteredRight.map(row => (
              <div key={row.id} className="p-3 bg-slate-950 rounded-lg border border-slate-800 text-sm">
                <div className="text-white font-bold mb-1">Host: {row.name}</div>
                <div className="text-slate-400 italic text-xs">ID: {row.host_id}</div>
                <div className="text-emerald-400 mt-2">Konum: {row.location}</div>
              </div>
            ))}
          </div>
        </div>

      </div>
    </div>
  );
};

export default SecureDataDashboard;