const {
  VARIANDID,
  valiVariant,
  vahetaVariant,
  looLayoutHTML,
  looSyndmuseKeha,
} = require("../../frontend/ab.js");

describe("A/B loogika", () => {
  test("valiVariant tagastab olemasoleva variandi", () => {
    const tulemus = valiVariant("variant_b", { sessioonId: "sess-1" });
    expect(tulemus.variant).toBe("variant_b");
    expect(tulemus.sessioonId).toBe("sess-1");
  });

  test("valiVariant kasutab juhuarvu deterministlikult", () => {
    const tulemus = valiVariant(null, { juhuarv: () => 0.99 });
    expect(VARIANDID).toContain(tulemus.variant);
  });

  test("vahetaVariant annab teise variandi", () => {
    expect(vahetaVariant("variant_a")).toBe("variant_b");
    expect(vahetaVariant("variant_b")).toBe("variant_a");
  });

  test("looLayoutHTML sisaldab variandi märksõnu", () => {
    expect(looLayoutHTML("variant_a")).toContain("Variant A");
    expect(looLayoutHTML("variant_b")).toContain("Variant B");
  });

  test("looSyndmuseKeha lisab metaandmed", () => {
    const keha = looSyndmuseKeha("variant_a", "katse", { sessioonId: "sess" });
    expect(keha.variant).toBe("variant_a");
    expect(keha.katsestaadium).toBe("katse");
    expect(keha.sessioonId).toBe("sess");
  });

  describe("Variandi salvestamine ja taastamine (localStorage mockimine)", () => {
    let localStorageMock = {};

    beforeEach(() => {
      localStorageMock = {};
      Object.defineProperty(window, "localStorage", {
        value: {
          getItem: jest.fn((key) => (key in localStorageMock ? localStorageMock[key] : null)),
          setItem: jest.fn((key, value) => (localStorageMock[key] = value)),
          removeItem: jest.fn((key) => delete localStorageMock[key]),
          clear: jest.fn(() => (localStorageMock = {})),
        },
        writable: true,
      });
    });

    afterEach(() => {
      // Clean up the mock after each test
      Object.defineProperty(window, "localStorage", {
        value: undefined,
        writable: true,
      });
    });

    test("salvestaVariant salvestab variandi localStorage'i", () => {
      ABTest.salvestaVariant("variant_b");
      expect(window.localStorage.setItem).toHaveBeenCalledWith(
        "kvaliteedijalg_variant",
        "variant_b"
      );
      expect(localStorageMock["kvaliteedijalg_variant"]).toBe("variant_b");
    });

    test("taastaVariant taastab variandi localStorage'ist", () => {
      localStorageMock["kvaliteedijalg_variant"] = "variant_a";
      const taastatud = ABTest.taastaVariant();
      expect(window.localStorage.getItem).toHaveBeenCalledWith(
        "kvaliteedijalg_variant"
      );
      expect(taastatud).toBe("variant_a");
    });

    test("taastaVariant tagastab null, kui localStorage on tühi", () => {
      const taastatud = ABTest.taastaVariant();
      expect(window.localStorage.getItem).toHaveBeenCalledWith(
        "kvaliteedijalg_variant"
      );
      expect(taastatud).toBeNull();
    });

    test("salvestaVariant ei tee midagi, kui localStorage pole saadaval", () => {
      Object.defineProperty(window, "localStorage", {
        value: undefined, // Simulate localStorage not available
        writable: true,
      });
      ABTest.salvestaVariant("variant_c");
      // Expect no errors and no calls to undefined localStorage
      expect(() => ABTest.salvestaVariant("variant_c")).not.toThrow();
    });

    test("taastaVariant tagastab null, kui localStorage pole saadaval", () => {
      Object.defineProperty(window, "localStorage", {
        value: undefined, // Simulate localStorage not available
        writable: true,
      });
      const taastatud = ABTest.taastaVariant();
      expect(taastatud).toBeNull();
    });
  });
});

