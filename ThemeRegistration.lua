local addonName = ...
local api = _G.ArmoryThemeAPI

if type(api) ~= 'table' or api.API_VERSION ~= 1
    or type(api.RegisterLegacyArtwork) ~= 'function' then
    print('Armory Prototype Art Pack: ArmoryThemeAPI v1 is unavailable.')
    return
end

local root = 'Interface\\AddOns\\ArmoryPrototype_ArtPack\\Textures\\Themes\\'

local registrations = {
    {
        id = 'modernarmory',
        settings = 'Cities/modernarmory/SettingsPanel.png',
        circle = 'Minimap/Circle/modernarmory.png',
        square = 'Minimap/Square/modernarmory.png',
    },
    { id = 'darkobsidian', settings = 'DarkObsidian/SettingsPanel.png' },
    {
        id = 'stormwind',
        settings = 'Cities/stormwind/SettingsPanel.png',
        circle = 'Minimap/Circle/stormwind.png',
        square = 'Minimap/Square/stormwind.png',
    },
    {
        id = 'ironforge',
        settings = 'Cities/ironforge/SettingsPanel.png',
        circle = 'Minimap/Circle/ironforge.png',
        square = 'Minimap/Square/ironforge.png',
    },
    {
        id = 'darnassus',
        settings = 'Cities/darnassus/SettingsPanel.png',
        circle = 'Minimap/Circle/darnassus.png',
        square = 'Minimap/Square/darnassus.png',
    },
    {
        id = 'gnomeregan',
        settings = 'Cities/gnomeregan/SettingsPanel.png',
        circle = 'Minimap/Circle/gnomeregan.png',
        square = 'Minimap/Square/gnomeregan.png',
    },
    {
        id = 'exodar',
        settings = 'Cities/exodar/SettingsPanel.png',
        circle = 'Minimap/Circle/exodar.png',
        square = 'Minimap/Square/exodar.png',
    },
    {
        id = 'gilneas',
        settings = 'Cities/gilneas/SettingsPanel.png',
        circle = 'Minimap/Circle/gilneas.png',
        square = 'Minimap/Square/gilneas.png',
    },
    {
        id = 'orgrimmar',
        settings = 'Cities/orgrimmar/SettingsPanel.png',
        circle = 'Minimap/Circle/orgrimmar.png',
        square = 'Minimap/Square/orgrimmar.png',
    },
    {
        id = 'darkspear',
        settings = 'Cities/darkspear/SettingsPanel.png',
        circle = 'Minimap/Circle/darkspear.png',
        square = 'Minimap/Square/darkspear.png',
    },
    {
        id = 'thunderbluff',
        settings = 'Cities/thunderbluff/SettingsPanel.png',
        circle = 'Minimap/Circle/thunderbluff.png',
        square = 'Minimap/Square/thunderbluff.png',
    },
    {
        id = 'undercity',
        settings = 'Cities/undercity/SettingsPanel.png',
        circle = 'Minimap/Circle/undercity.png',
        square = 'Minimap/Square/undercity.png',
    },
    {
        id = 'silvermoon',
        settings = 'Cities/silvermoon/SettingsPanel.png',
        circle = 'Minimap/Circle/silvermoon.png',
        square = 'Minimap/Square/silvermoon.png',
    },
    {
        id = 'bilgewater',
        settings = 'Cities/bilgewater/SettingsPanel.png',
        circle = 'Minimap/Circle/bilgewater.png',
        square = 'Minimap/Square/bilgewater.png',
    },
}

for _, registration in ipairs(registrations) do
    local textures = {
        ['settings.background'] = root .. registration.settings,
    }

    if registration.circle then
        textures['minimap.border.circle'] = root .. registration.circle
    end
    if registration.square then
        textures['minimap.border.square'] = root .. registration.square
    end

    local registered, result = api:RegisterLegacyArtwork(addonName, {
        apiVersion = 1,
        id = registration.id,
        textures = textures,
    })
    if not registered then
        print(('Armory Prototype Art Pack: artwork registration failed for %s: %s')
            :format(registration.id, tostring(result)))
    end
end
