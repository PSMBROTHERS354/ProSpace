import { useEffect, useMemo, useState } from 'react';
import { apiFetch } from '../api/client.js';

const initialForm = {
  cpu_name: '',
  gpu_name: '',
  ram_gb: 16,
  storage_gb: 512,
  storage_type: 'ssd',
  os_name: 'Windows 11',
};

function PcSpecsPage() {
  const [form, setForm] = useState(initialForm);
  const [specId, setSpecId] = useState(null);
  const [loading, setLoading] = useState(true);
  const [saving, setSaving] = useState(false);
  const [error, setError] = useState('');
  const [success, setSuccess] = useState('');

  const pageMode = useMemo(() => (specId ? 'Update saved PC' : 'Create your PC profile'), [specId]);

  useEffect(() => {
    async function loadSpecs() {
      setLoading(true);
      setError('');
      try {
        const specs = await apiFetch('/pc-specs/me');
        if (specs.length > 0) {
          const first = specs[0];
          setSpecId(first.id);
          setForm({
            cpu_name: first.cpu_name || '',
            gpu_name: first.gpu_name || '',
            ram_gb: first.ram_gb || 16,
            storage_gb: first.storage_gb || 512,
            storage_type: first.storage_type || 'ssd',
            os_name: first.os_name || 'Windows 11',
          });
        }
      } catch (err) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    }

    loadSpecs();
  }, []);

  async function handleSubmit(event) {
    event.preventDefault();
    setSaving(true);
    setError('');
    setSuccess('');

    try {
      const path = specId ? `/pc-specs/${specId}` : '/pc-specs';
      const method = specId ? 'PUT' : 'POST';
      const response = await apiFetch(path, {
        method,
        body: JSON.stringify({
          ...form,
          ram_gb: Number(form.ram_gb),
          storage_gb: Number(form.storage_gb),
        }),
      });
      if (!specId) setSpecId(response.id);
      setSuccess(specId ? 'PC specs updated successfully.' : 'PC specs saved successfully.');
    } catch (err) {
      setError(err.message);
    } finally {
      setSaving(false);
    }
  }

  if (loading) {
    return <div className="page-state">Loading your saved PC specs...</div>;
  }

  return (
    <section className="content-grid two-column-layout">
      <div className="card intro-card">
        <p className="eyebrow">My PC</p>
        <h1>{pageMode}</h1>
        <p>
          Enter your hardware once. ProSpace uses these details when you run a compatibility check on a game page.
        </p>
        <ul className="feature-list">
          <li>CPU and GPU names are stored as text for flexible matching.</li>
          <li>RAM and storage are saved as numeric values for comparison.</li>
          <li>You can update this profile any time.</li>
        </ul>
      </div>

      <form className="card form-card" onSubmit={handleSubmit}>
        <label className="field">
          <span>CPU name</span>
          <input
            value={form.cpu_name}
            onChange={(e) => setForm({ ...form, cpu_name: e.target.value })}
            placeholder="Ryzen 5 5600H"
            required
          />
        </label>

        <label className="field">
          <span>GPU name</span>
          <input
            value={form.gpu_name}
            onChange={(e) => setForm({ ...form, gpu_name: e.target.value })}
            placeholder="RTX 3050 Laptop GPU"
            required
          />
        </label>

        <div className="field-row">
          <label className="field">
            <span>RAM (GB)</span>
            <input
              type="number"
              min="1"
              value={form.ram_gb}
              onChange={(e) => setForm({ ...form, ram_gb: e.target.value })}
              required
            />
          </label>

          <label className="field">
            <span>Storage (GB)</span>
            <input
              type="number"
              min="1"
              value={form.storage_gb}
              onChange={(e) => setForm({ ...form, storage_gb: e.target.value })}
              required
            />
          </label>
        </div>

        <div className="field-row">
          <label className="field">
            <span>Storage type</span>
            <select
              value={form.storage_type}
              onChange={(e) => setForm({ ...form, storage_type: e.target.value })}
            >
              <option value="ssd">SSD</option>
              <option value="hdd">HDD</option>
              <option value="nvme">NVMe</option>
            </select>
          </label>

          <label className="field">
            <span>Operating system</span>
            <input
              value={form.os_name}
              onChange={(e) => setForm({ ...form, os_name: e.target.value })}
              placeholder="Windows 11"
              required
            />
          </label>
        </div>

        {error && <p className="form-error">{error}</p>}
        {success && <p className="form-success">{success}</p>}

        <button type="submit" className="button button-primary" disabled={saving}>
          {saving ? 'Saving...' : specId ? 'Update specs' : 'Save specs'}
        </button>
      </form>
    </section>
  );
}

export default PcSpecsPage;
