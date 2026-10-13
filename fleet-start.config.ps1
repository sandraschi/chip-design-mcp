# Per-repo fleet start config for chip-design-mcp
# Edit ports/backend target here - start.ps1 is fleet-standard.
@{
    Name         = 'chip-design-mcp'
    BackendPort  = 11022
    FrontendPort = 11023
    HealthPath   = '/api/v1/status'
    WebRoot      = 'webapp'
    Backend = @{
        Kind          = 'uvicorn'
        UvicornTarget = 'chip_design_mcp.server:app'
        SyncExtras    = @('dev')
        SyncOnStart  = $true
        Env           = @{ WEB_PORT = '11022' }
    }
    Frontend = @{
        Kind           = 'vite-npm'
        PackageManager = 'npm'
        PortEnvVar     = 'VITE_PORT'
        ApiTargetEnv   = 'VITE_API_TARGET'
    }
}
