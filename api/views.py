from rest_framework import viewsets
from .models import Usuario, Rol
from .serializers import UsuarioSerializer, RolSerializer
from rest_framework.decorators import action
from rest_framework.response import Response


class RolViewSet(viewsets.ModelViewSet):
    queryset = Rol.objects.all()
    serializer_class = RolSerializer


class UsuarioViewSet(viewsets.ModelViewSet):
    queryset = Usuario.objects.all()
    serializer_class = UsuarioSerializer

    @action(detail=False, methods=['post'])
    def login(self, request):
        correo = request.data.get('correo')
        contrasena = request.data.get('contrasena')

        try:
            usuario = Usuario.objects.get(nombre=correo, contrasena=contrasena)
            return Response({
                'mensaje': 'inicio de sesion valido',
                'usuario_id': usuario.id
            })
        except Usuario.DoesNotExist:
            return Response({
                'mensaje': 'credenciales incorrectas'
            }, status=400)