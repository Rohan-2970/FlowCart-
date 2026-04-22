"use client";

import { useEffect, useMemo, useState } from "react";
import type { CSSProperties, ReactNode } from "react";
import type { Area, JourneyStep, Metric, Recommendation } from "@/data/caseStudy";

type CaseStudyResponse = {
  product: {
    name: string;
    category: string;
    summary: string;
    objective: string;
    persona: string;
  };
  diagnostics: string[];
  journey: JourneyStep[];
  recommendations: Recommendation[];
  metrics: Metric[];
  generatedAt: string;
};

const areas: Array<Area | "all"> = ["all", "navigation", "discovery", "checkout", "retention"];

const areaLabels: Record<Area | "all", string> = {
  all: "All",
  navigation: "Navigation",
  discovery: "Discovery",
  checkout: "Checkout",
  retention: "Retention"
};

const areaIcons: Record<Area, ReactNode> = {
  navigation: (
    <svg viewBox="0 0 24 24" aria-hidden="true">
      <path d="M4 6h16M4 12h10M4 18h16" />
    </svg>
  ),
  discovery: (
    <svg viewBox="0 0 24 24" aria-hidden="true">
      <path d="m15 15 5 5M10.5 17a6.5 6.5 0 1 1 0-13 6.5 6.5 0 0 1 0 13Z" />
    </svg>
  ),
  checkout: (
    <svg viewBox="0 0 24 24" aria-hidden="true">
      <path d="M5 7h14l-1.4 11H6.4L5 7ZM8 7a4 4 0 0 1 8 0" />
    </svg>
  ),
  retention: (
    <svg viewBox="0 0 24 24" aria-hidden="true">
      <path d="M12 21s-7-4.2-7-10a4 4 0 0 1 7-2.7A4 4 0 0 1 19 11c0 5.8-7 10-7 10Z" />
    </svg>
  )
};

export default function Home() {
  const [caseStudy, setCaseStudy] = useState<CaseStudyResponse | null>(null);
  const [selectedArea, setSelectedArea] = useState<Area | "all">("all");
  const [activeStep, setActiveStep] = useState("search");
  const [isLoading, setIsLoading] = useState(true);

  useEffect(() => {
    async function loadCaseStudy() {
      const response = await fetch("/api/case-study");
      const data = (await response.json()) as CaseStudyResponse;
      setCaseStudy(data);
      setIsLoading(false);
    }

    loadCaseStudy();
  }, []);

  const filteredRecommendations = useMemo(() => {
    if (!caseStudy) {
      return [];
    }

    if (selectedArea === "all") {
      return caseStudy.recommendations;
    }

    return caseStudy.recommendations.filter((item) => item.area === selectedArea);
  }, [caseStudy, selectedArea]);

  const activeJourney = caseStudy?.journey.find((step) => step.id === activeStep) ?? caseStudy?.journey[0];

  if (isLoading || !caseStudy) {
    return (
      <main className="loading-screen">
        <div className="loader" />
        <p>Loading product case study</p>
      </main>
    );
  }

  return (
    <main>
      <section className="hero" aria-labelledby="hero-title">
        <div className="hero-shade" />
        <nav className="topbar" aria-label="Primary navigation">
          <a href="#analysis" className="brand-mark">
            FlowCart
          </a>
          <div className="nav-links">
            <a href="#journey">Journey</a>
            <a href="#recommendations">Recommendations</a>
            <a href="#metrics">Metrics</a>
          </div>
        </nav>

        <div className="hero-content">
          <p className="eyebrow">{caseStudy.product.category}</p>
          <h1 id="hero-title">{caseStudy.product.name}</h1>
          <p className="hero-copy">{caseStudy.product.summary}</p>
          <div className="hero-actions">
            <a href="#recommendations" className="primary-action">
              View recommendations
            </a>
            <a href="/api/case-study" className="secondary-action">
              Open API
            </a>
          </div>
        </div>

        <div className="phone-stage" aria-label="Mobile checkout preview">
          <div className="phone-shell">
            <div className="phone-status">
              <span>9:41</span>
              <span>5G</span>
            </div>
            <div className="app-search">
              <svg viewBox="0 0 24 24" aria-hidden="true">
                <path d="m15 15 5 5M10.5 17a6.5 6.5 0 1 1 0-13 6.5 6.5 0 0 1 0 13Z" />
              </svg>
              <span>wireless headphones</span>
            </div>
            <div className="product-visual">
              <div className="headphone-shape">
                <span />
                <span />
              </div>
            </div>
            <div className="product-copy">
              <span>Recommended match</span>
              <strong>Studio Max Pro</strong>
              <p>Free delivery tomorrow</p>
            </div>
            <div className="checkout-strip">
              <span>Total</span>
              <strong>$129</strong>
            </div>
          </div>
        </div>
      </section>

      <section className="analysis" id="analysis">
        <div className="section-heading">
          <p className="eyebrow">Product analysis</p>
          <h2>Where the mobile experience leaks momentum</h2>
        </div>
        <div className="diagnostic-list">
          {caseStudy.diagnostics.map((item, index) => (
            <article key={item} className="diagnostic-row">
              <span>{String(index + 1).padStart(2, "0")}</span>
              <p>{item}</p>
            </article>
          ))}
        </div>
      </section>

      <section className="journey" id="journey">
        <div className="section-heading compact">
          <p className="eyebrow">Journey map</p>
          <h2>Friction by workflow stage</h2>
        </div>
        <div className="journey-grid">
          <div className="journey-rail" role="tablist" aria-label="Journey steps">
            {caseStudy.journey.map((step) => (
              <button
                key={step.id}
                type="button"
                role="tab"
                aria-selected={activeStep === step.id}
                className={activeStep === step.id ? "step-button is-active" : "step-button"}
                onClick={() => setActiveStep(step.id)}
              >
                <span className="step-icon">{areaIcons[step.area]}</span>
                <span>{step.label}</span>
                <strong>{step.severity}</strong>
              </button>
            ))}
          </div>

          {activeJourney && (
            <article className="journey-detail">
              <div>
                <span className="area-tag">{areaLabels[activeJourney.area]}</span>
                <h3>{activeJourney.label}</h3>
              </div>
              <dl>
                <div>
                  <dt>Current state</dt>
                  <dd>{activeJourney.currentState}</dd>
                </div>
                <div>
                  <dt>Friction point</dt>
                  <dd>{activeJourney.friction}</dd>
                </div>
                <div>
                  <dt>User signal</dt>
                  <dd>{activeJourney.userSignal}</dd>
                </div>
              </dl>
              <div className="severity-meter" aria-label={`Severity ${activeJourney.severity} out of 100`}>
                <span style={{ width: `${activeJourney.severity}%` }} />
              </div>
            </article>
          )}
        </div>
      </section>

      <section className="recommendations" id="recommendations">
        <div className="section-heading compact">
          <p className="eyebrow">Hypothesis-driven recommendations</p>
          <h2>Prioritized product changes</h2>
        </div>
        <div className="filter-bar" aria-label="Recommendation filters">
          {areas.map((area) => (
            <button
              key={area}
              type="button"
              className={selectedArea === area ? "filter-button is-active" : "filter-button"}
              onClick={() => setSelectedArea(area)}
            >
              {areaLabels[area]}
            </button>
          ))}
        </div>
        <div className="recommendation-list">
          {filteredRecommendations.map((item) => (
            <article key={item.id} className="recommendation-row">
              <div className="recommendation-icon">{areaIcons[item.area]}</div>
              <div>
                <span>{areaLabels[item.area]}</span>
                <h3>{item.title}</h3>
                <p>{item.hypothesis}</p>
                <p>{item.action}</p>
              </div>
              <div className="recommendation-meta">
                <span>{item.effort} effort</span>
                <strong>{item.confidence}%</strong>
                <small>{item.expectedImpact}</small>
              </div>
            </article>
          ))}
        </div>
      </section>

      <section className="metrics" id="metrics">
        <div className="section-heading compact">
          <p className="eyebrow">Success metrics</p>
          <h2>How impact will be evaluated</h2>
        </div>
        <div className="metric-grid">
          {caseStudy.metrics.map((metric) => (
            <article key={metric.id} className="metric-tile">
              <div className="metric-ring" style={{ "--value": metric.value } as CSSProperties}>
                <span>{metric.value}</span>
              </div>
              <h3>{metric.label}</h3>
              <div className="metric-values">
                <span>Baseline {metric.baseline}</span>
                <strong>Target {metric.target}</strong>
              </div>
              <p>{metric.rationale}</p>
            </article>
          ))}
        </div>
      </section>

      <section className="delivery">
        <div>
          <p className="eyebrow">Ready to deploy</p>
          <h2>Frontend, backend, and data contract are connected.</h2>
        </div>
        <p>
          The page fetches live structured data from <code>/api/case-study</code>, so the same backend can power
          future admin screens, analytics exports, or CMS integration.
        </p>
      </section>
    </main>
  );
}
