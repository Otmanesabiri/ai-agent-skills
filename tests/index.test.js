import test from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

import pluginDefault, {
  AiAgentSkillsPlugin,
  listSkills,
  parseFrontmatter,
} from "../index.js";

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const SKILLS_DIR = path.join(ROOT, "skills");

test("parseFrontmatter handles folded blocks, quoted strings, and CRLF", () => {
  const sample = [
    "---",
    "name: demo-skill",
    "description: >",
    "  Use for demo tasks when testing.",
    "  Skip for production.",
    'license: "MIT"',
    "---",
    "# Demo Skill",
    "Body text.",
  ].join("\r\n");

  const { frontmatter, content } = parseFrontmatter(sample);
  assert.equal(frontmatter.name, "demo-skill");
  assert.equal(
    frontmatter.description,
    "Use for demo tasks when testing. Skip for production."
  );
  assert.equal(frontmatter.license, "MIT");
  assert.match(content, /^# Demo Skill/);
});

test("parseFrontmatter returns raw content when frontmatter is absent", () => {
  const plain = "# Plain markdown\nNo frontmatter here.";
  const { frontmatter, content } = parseFrontmatter(plain);
  assert.deepEqual(frontmatter, {});
  assert.equal(content, plain);
});

test("listSkills discovers every skill directory with valid metadata", () => {
  const expectedDirs = fs
    .readdirSync(SKILLS_DIR, { withFileTypes: true })
    .filter((d) => d.isDirectory() && !d.name.startsWith("."))
    .map((d) => d.name)
    .sort();

  const skills = listSkills();
  const discoveredIds = skills.map((s) => s.id).sort();

  assert.deepEqual(discoveredIds, expectedDirs);
  assert.ok(skills.length >= 19, `expected at least 19 skills, got ${skills.length}`);
  for (const skill of skills) {
    assert.equal(skill.name, skill.id);
    assert.ok(skill.description && skill.description.startsWith("Use "));
    assert.ok(skill.content.includes("# "));
    assert.ok(fs.existsSync(skill.path));
  }
});

test("AiAgentSkillsPlugin (OpenCode v1) registers skillsDir once", async () => {
  const hooks = await AiAgentSkillsPlugin();
  const config = {};
  await hooks.config(config);
  await hooks.config(config); // idempotent

  assert.deepEqual(config.skills.paths, [SKILLS_DIR]);

  // V2 shape (array) should be left untouched by V1 hook
  const v2Config = { skills: [] };
  await hooks.config(v2Config);
  assert.deepEqual(v2Config.skills, []);
});

test("default.setup (OpenCode v2) registers all skills and survives host rejections", async () => {
  assert.equal(pluginDefault.id, "ai-agent-skills");

  // Calling with V1-like ctx (no skill.transform) should no-op cleanly
  await pluginDefault.setup({});
  await pluginDefault.setup(null);

  const added = [];
  const originalError = console.error;
  let errorsLogged = 0;
  console.error = () => {
    errorsLogged += 1;
  };
  try {
    await pluginDefault.setup({
      skill: {
        transform: async (fn) => {
          fn({
            add: (skill) => {
              if (skill.id === "five-whys") {
                throw new Error("simulated duplicate");
              }
              added.push(skill.id);
            },
          });
        },
      },
    });
  } finally {
    console.error = originalError;
  }

  const total = listSkills().length;
  assert.equal(added.length, total - 1);
  assert.equal(errorsLogged, 1);
});
