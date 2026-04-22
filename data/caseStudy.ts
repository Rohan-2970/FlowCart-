export type Area = "navigation" | "discovery" | "checkout" | "retention";

export type JourneyStep = {
  id: string;
  label: string;
  area: Area;
  currentState: string;
  friction: string;
  userSignal: string;
  severity: number;
};

export type Recommendation = {
  id: string;
  area: Area;
  title: string;
  hypothesis: string;
  action: string;
  expectedImpact: string;
  effort: "Low" | "Medium" | "High";
  confidence: number;
};

export type Metric = {
  id: string;
  label: string;
  baseline: string;
  target: string;
  rationale: string;
  value: number;
};

export const caseStudy = {
  product: {
    name: "FlowCart Mobile",
    category: "Retail mobile commerce",
    summary:
      "A product case study focused on removing friction from navigation, discovery, and checkout so mobile shoppers can find relevant products and complete purchases faster.",
    objective:
      "Increase conversion and repeat use by improving search quality, personalizing discovery, and reducing checkout effort.",
    persona:
      "Busy mobile shoppers who compare products quickly and expect saved preferences, transparent delivery details, and a low-effort checkout."
  },
  diagnostics: [
    "Search results lacked typo tolerance, useful filters, and ranking cues, which slowed product discovery.",
    "Category navigation required too many taps and did not preserve user context between browsing sessions.",
    "Checkout asked for repeated address and payment details, creating avoidable abandonment moments.",
    "Recommendation surfaces were generic and did not reflect browsing behavior, purchase history, or intent signals."
  ],
  journey: [
    {
      id: "home",
      label: "Home entry",
      area: "navigation",
      currentState: "Promotional modules dominate the first screen.",
      friction: "Users need extra scrolling before reaching categories or recently viewed items.",
      userSignal: "High bounce from first session and shallow scroll depth.",
      severity: 58
    },
    {
      id: "browse",
      label: "Browse categories",
      area: "navigation",
      currentState: "Category tree is deep and resets after every product detail view.",
      friction: "Users lose context and must repeat prior navigation choices.",
      userSignal: "Repeated backtracking and elevated time to first product view.",
      severity: 72
    },
    {
      id: "search",
      label: "Search and filter",
      area: "discovery",
      currentState: "Search has basic exact-match behavior and crowded filter controls.",
      friction: "Misspellings and broad queries return weak results with little guidance.",
      userSignal: "Frequent search reformulation and filter abandonment.",
      severity: 81
    },
    {
      id: "product",
      label: "Product detail",
      area: "discovery",
      currentState: "Recommendation modules are generic and not tied to intent.",
      friction: "Users do not get useful alternatives when the selected item is not ideal.",
      userSignal: "Low recommendation click-through and low add-to-cart assist rate.",
      severity: 63
    },
    {
      id: "checkout",
      label: "Checkout",
      area: "checkout",
      currentState: "Address, delivery, promo, and payment steps are separated.",
      friction: "Users face repeated form entry and unclear delivery costs.",
      userSignal: "Cart abandonment spikes at shipping and payment review.",
      severity: 88
    }
  ] satisfies JourneyStep[],
  recommendations: [
    {
      id: "smart-search",
      area: "discovery",
      title: "Improve search relevance",
      hypothesis:
        "If search handles typos, synonyms, and intent-based ranking, users will reach viable products with fewer reformulations.",
      action:
        "Add typo tolerance, query suggestions, ranked facets, recent searches, and an empty-state recovery path.",
      expectedImpact: "Higher product-detail views from search and lower search exit rate.",
      effort: "High",
      confidence: 86
    },
    {
      id: "personalized-rails",
      area: "retention",
      title: "Personalize recommendation rails",
      hypothesis:
        "If recommendations reflect browsing behavior, preferences, and cart intent, users will discover more relevant alternatives.",
      action:
        "Introduce rails for recently viewed, similar items, saved brands, replenishment, and cart-adjacent add-ons.",
      expectedImpact: "Higher repeat sessions, recommendation CTR, and add-to-cart assist rate.",
      effort: "Medium",
      confidence: 78
    },
    {
      id: "navigation-memory",
      area: "navigation",
      title: "Streamline navigation memory",
      hypothesis:
        "If the app preserves category, filter, and scroll state, shoppers will compare products without losing context.",
      action:
        "Persist browse state, expose breadcrumb chips, and add quick jumps for category, filter, and sort changes.",
      expectedImpact: "Reduced time to product view and fewer dead-end navigation loops.",
      effort: "Medium",
      confidence: 82
    },
    {
      id: "one-page-checkout",
      area: "checkout",
      title: "Compress checkout decisions",
      hypothesis:
        "If delivery, promo, payment, and review are consolidated, users will complete checkout with fewer interruptions.",
      action:
        "Build a one-page checkout with saved defaults, inline validation, transparent fees, and express payment options.",
      expectedImpact: "Higher checkout completion and lower abandonment at payment review.",
      effort: "High",
      confidence: 90
    }
  ] satisfies Recommendation[],
  metrics: [
    {
      id: "conversion",
      label: "Conversion rate",
      baseline: "3.2%",
      target: "4.1%",
      rationale: "Measures whether discovery and checkout changes translate into completed purchases.",
      value: 78
    },
    {
      id: "session",
      label: "Session duration",
      baseline: "4m 10s",
      target: "5m 05s",
      rationale: "Tracks deeper product exploration without adding unnecessary task time.",
      value: 66
    },
    {
      id: "retention",
      label: "30-day retention",
      baseline: "21%",
      target: "27%",
      rationale: "Captures whether personalized discovery and saved context create repeat value.",
      value: 71
    },
    {
      id: "abandonment",
      label: "Checkout abandonment",
      baseline: "48%",
      target: "36%",
      rationale: "Confirms that checkout simplification removes the biggest conversion leak.",
      value: 74
    }
  ] satisfies Metric[]
};
