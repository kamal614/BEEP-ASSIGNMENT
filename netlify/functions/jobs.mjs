import { readFileSync } from "node:fs";

const jobs = JSON.parse(readFileSync(new URL("../../data/jobs.json", import.meta.url), "utf8"));

const cityAliases = {
  bangalore: "Bengaluru",
  gurgaon: "Gurugram",
  delhi: "New Delhi",
  "navi mumbai": "Mumbai",
};

function normalizeCity(city) {
  const value = city.trim().toLowerCase();
  return cityAliases[value] ?? value.replace(/\b\w/g, (letter) => letter.toUpperCase());
}

function minimumYears(experience) {
  const value = experience.toLowerCase();
  if (value.includes("fresher") || value.includes("intern")) return 0;
  const years = [...value.matchAll(/\d+/g)].map(([year]) => Number(year));
  return years.length ? Math.min(...years) : null;
}

function fresherSearch(city, role) {
  const seen = new Set();
  const cleaned = jobs.filter((job) => {
    const key = [job.company, job.title, normalizeCity(job.city)]
      .map((value) => value.trim().toLowerCase())
      .join("|");
    if (seen.has(key)) return false;
    seen.add(key);
    return minimumYears(job.experience) <= 1;
  }).map((job) => ({ ...job, city: normalizeCity(job.city) }));

  return cleaned
    .filter((job) => !city || job.city.toLowerCase() === normalizeCity(city).toLowerCase())
    .filter((job) => !role || job.title.toLowerCase().includes(role.trim().toLowerCase()))
    .sort((first, second) => second.posted_on.localeCompare(first.posted_on));
}

export default async (request) => {
  const url = new URL(request.url);
  const jobs = fresherSearch(url.searchParams.get("city"), url.searchParams.get("q"));
  return Response.json(jobs, {
    headers: { "Cache-Control": "public, max-age=300" },
  });
};
