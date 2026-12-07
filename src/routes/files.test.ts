import { describe, expect, it } from "vitest";
import { localFileUrl } from "./files";

describe("localFileUrl", () => {
  const origin = "https://localhost";
  it("turns a file URL root into the local server's file address", () => {
    expect(localFileUrl(origin, "file:///data/user/0/app.versta.ride/files", "packs/lea-valley/133d0ee215f86746"))
      .toBe("https://localhost/_capacitor_file_/data/user/0/app.versta.ride/files/packs/lea-valley/133d0ee215f86746");
  });
  it("accepts a plain absolute root and drops doubled slashes", () => {
    expect(localFileUrl(origin + "/", "/data/user/0/app.versta.ride/files/", "packs/x/1"))
      .toBe("https://localhost/_capacitor_file_/data/user/0/app.versta.ride/files/packs/x/1");
  });
  it("never hands back a file URL", () => {
    expect(localFileUrl(origin, "file:///data/data/app/files", "packs/a/b")).not.toContain("file:");
  });
});
