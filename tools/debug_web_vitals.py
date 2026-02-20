#!/usr/bin/env python3
"""
Debug script to check Core Web Vitals integration
"""

import asyncio
import logging
from lowcode_scanner.core import LowCodePerformanceScanner, ScannerConfig
from lowcode_scanner.models import ScenarioType

# Set up detailed logging
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

async def debug_core_web_vitals():
    """Debug Core Web Vitals integration."""
    
    # Create scanner config
    config = ScannerConfig()
    config.scenarios = [ScenarioType.HOMEPAGE_LOAD]
    
    logger.info("Creating scanner...")
    scanner = LowCodePerformanceScanner(config)
    
    # Test URL
    test_url = "https://example.com"
    logger.info(f"Testing Core Web Vitals for: {test_url}")
    
    try:
        # Run scan
        result = await scanner.scan_url(test_url, "debug_test")
        
        logger.info(f"Scan success: {result.success}")
        if result.success:
            logger.info(f"Overall score: {result.performance_matrix.overall_score}")
            logger.info(f"Number of scenarios: {len(result.performance_matrix.scenarios)}")
            
            if result.performance_matrix.scenarios:
                scenario = result.performance_matrix.scenarios[0]
                logger.info(f"Scenario: {scenario.scenario_type}")
                logger.info(f"FCP: {scenario.core_web_vitals.first_contentful_paint_ms}")
                logger.info(f"LCP: {scenario.core_web_vitals.largest_contentful_paint_ms}")
                logger.info(f"CLS: {scenario.core_web_vitals.cumulative_layout_shift}")
            else:
                logger.warning("No scenarios found in results!")
        else:
            logger.error(f"Scan failed: {result.error_message}")
            
    except Exception as e:
        logger.error(f"Error: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(debug_core_web_vitals())
