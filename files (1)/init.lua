-- Untested skeleton. Generated from sheets/*.json; sheets are the source of truth.
GM.Name = "The Neighbor's House"
DeriveGamemode("sandbox")  -- keeps Physgun and Toolgun

local function load(name)
  return util.JSONToTable(file.Read("gamemodes/neighbors_house/sheets/" .. name .. ".json", "GAME") or "[]") or {}
end

function GM:Initialize()
  self.Sheets = { neighbor = load("neighbor"), rooms = load("rooms"), items = load("items"), sources = load("sources") }
end

function GM:InitPostEntity()
  -- TODO after sheets are filled: spawn items per items.json, spawn neighbor per neighbor.json
end
