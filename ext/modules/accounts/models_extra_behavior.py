
class BehaviorAccount:

    def hola(self):
        print('Hola Mundo')

    def saveme(self, force_insert=False, force_update=False, using=None, update_fields=None, request=None):
        print(self.name)

    class Meta:
        abstract = True