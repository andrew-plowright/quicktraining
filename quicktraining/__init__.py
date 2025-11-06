def classFactory(iface):

    from .quick_training_plugin import QuickTrainingPlugin

    return QuickTrainingPlugin(iface)
